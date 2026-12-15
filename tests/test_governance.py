"""Governance, change-scanner, and PDF-compiler test suite."""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / ".agents"))
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import guard_mcp  # noqa: E402
import scan_changes  # noqa: E402

SANTIAGO_TZ = ZoneInfo("America/Santiago")
FUNDAMENTALS_CAL_ID = "fundamentals-cal-id@group.calendar.google.com"
PLANNING_CAL_ID = "planning-efficiency@group.calendar.google.com"
PRIMARY_CAL_ID = "brasch2000@gmail.com"


def _write_state(
    repo_root: Path,
    *,
    config_freeze_enabled: bool = False,
) -> None:
    state_dir = repo_root / "state"
    state_dir.mkdir(parents=True, exist_ok=True)
    state = {
        "config_freeze_enabled": config_freeze_enabled,
        "calendars": {
            "read_write": {
                "FUNDAMENTALS": FUNDAMENTALS_CAL_ID,
            },
            "read_only": {
                "primary": PRIMARY_CAL_ID,
                "Planning, Efficiency": PLANNING_CAL_ID,
            },
        },
    }
    (state_dir / "semester_state.json").write_text(
        json.dumps(state, indent=2),
        encoding="utf-8",
    )


def _mcp_payload(tool_name: str, arguments: dict) -> dict:
    return {
        "toolCall": {
            "name": "call_mcp_tool",
            "args": {
                "ServerName": "google-calendar",
                "ToolName": tool_name,
                "Arguments": arguments,
            },
        }
    }


def test_agents_md_size() -> None:
    agents_md = REPO_ROOT / "AGENTS.md"
    assert agents_md.is_file(), "AGENTS.md must exist at repo root"
    assert agents_md.stat().st_size <= 4096


def test_hooks_json_valid() -> None:
    hooks_path = REPO_ROOT / ".agents" / "hooks.json"
    assert hooks_path.is_file()
    raw = hooks_path.read_text(encoding="utf-8")
    data = json.loads(raw)
    assert "academic-ops-governance" in data
    gov = data["academic-ops-governance"]
    assert "PreToolUse" in gov
    assert isinstance(gov["PreToolUse"], list) and len(gov["PreToolUse"]) >= 2

    commands = [
        hook["command"]
        for entry in gov["PreToolUse"]
        for hook in entry.get("hooks", [])
    ]
    assert commands
    for cmd in commands:
        assert "python3" not in cmd
        assert "python " in cmd


def test_guard_mcp_calendar_rules(tmp_path: Path) -> None:
    _write_state(tmp_path, config_freeze_enabled=False)

    # create_event without wbs_id -> deny
    res = guard_mcp.evaluate_hook(
        _mcp_payload(
            "create_event",
            {"calendarId": FUNDAMENTALS_CAL_ID, "summary": "Study", "description": "no tag"},
        ),
        repo_root=tmp_path,
    )
    assert res["decision"] == "deny"

    # create_event with wbs_id on FUNDAMENTALS (read_write) -> allow
    res = guard_mcp.evaluate_hook(
        _mcp_payload(
            "create_event",
            {
                "calendarId": FUNDAMENTALS_CAL_ID,
                "summary": "Study",
                "description": "wbs_id: ICS2122-01",
            },
        ),
        repo_root=tmp_path,
    )
    assert res["decision"] == "allow"

    # create_event with wbs_id on read_only calendars or omitted calendarId -> deny
    for cal in (PRIMARY_CAL_ID, PLANNING_CAL_ID, "", None):
        args = {"summary": "Study", "description": "wbs_id: ICS2122-01"}
        if cal is not None:
            args["calendarId"] = cal
        res = guard_mcp.evaluate_hook(
            _mcp_payload("create_event", args),
            repo_root=tmp_path,
        )
        assert res["decision"] == "deny"

    # delete_event on read_write -> force_ask
    res = guard_mcp.evaluate_hook(
        _mcp_payload(
            "delete_event",
            {"calendarId": FUNDAMENTALS_CAL_ID, "eventId": "evt_1"},
        ),
        repo_root=tmp_path,
    )
    assert res["decision"] == "force_ask"

    # delete_task -> force_ask
    res = guard_mcp.evaluate_hook(
        {
            "toolCall": {
                "name": "call_mcp_tool",
                "args": {
                    "ServerName": "google-tasks",
                    "ToolName": "delete_task",
                    "Arguments": {"tasklist": "@default", "task": "t1"},
                },
            }
        },
        repo_root=tmp_path,
    )
    assert res["decision"] == "force_ask"

    # Direct mcp_* tool name and snake_case fallback
    res_direct = guard_mcp.evaluate_hook(
        {
            "tool_name": "mcp_google-calendar_create_event",
            "arguments": {
                "calendarId": FUNDAMENTALS_CAL_ID,
                "summary": "Review",
            },
        },
        repo_root=tmp_path,
    )
    assert res_direct["decision"] == "deny"

    # delete_event on read_only -> deny
    res = guard_mcp.evaluate_hook(
        _mcp_payload(
            "delete_event",
            {"calendarId": PLANNING_CAL_ID, "eventId": "evt_2"},
        ),
        repo_root=tmp_path,
    )
    assert res["decision"] == "deny"


def test_guard_mcp_error_log_protection(tmp_path: Path) -> None:
    _write_state(tmp_path, config_freeze_enabled=False)
    err_log = tmp_path / "courses" / "ICS2122" / "04_error_log.md"

    # write_file on non-existent 04_error_log.md -> allow
    res = guard_mcp.evaluate_hook(
        {"toolCall": {"name": "write_file", "args": {"Path": str(err_log), "Content": "# Log\n"}}},
        repo_root=tmp_path,
    )
    assert res["decision"] == "allow"

    # Create the file, then edit_file and write_file must deny
    err_log.parent.mkdir(parents=True, exist_ok=True)
    err_log.write_text("# Error Log\n", encoding="utf-8")

    res_edit = guard_mcp.evaluate_hook(
        {
            "toolCall": {
                "name": "edit_file",
                "args": {"Path": str(err_log), "Target": "# Error Log", "Replacement": "# Changed"},
            }
        },
        repo_root=tmp_path,
    )
    assert res_edit["decision"] == "deny"

    res_write = guard_mcp.evaluate_hook(
        {
            "toolCall": {
                "name": "write_file",
                "args": {"Path": str(err_log), "Content": "# Overwrite", "Overwrite": True},
            }
        },
        repo_root=tmp_path,
    )
    assert res_write["decision"] == "deny"


def test_guard_mcp_config_freeze(tmp_path: Path) -> None:
    _write_state(tmp_path, config_freeze_enabled=True)
    wednesday_10am = datetime(2026, 4, 8, 10, 0, tzinfo=SANTIAGO_TZ)
    sunday_615pm = datetime(2026, 4, 12, 18, 15, tzinfo=SANTIAGO_TZ)

    protected_paths = [
        "AGENTS.md",
        ".agents/guard_mcp.py",
        ".agents/skills/daily-replan/SKILL.md",
        "docs/wiki/00.md",
        "~/.gemini/config/mcp_config.json",
    ]
    for path in protected_paths:
        res = guard_mcp.evaluate_hook(
            {"toolCall": {"name": "write_file", "args": {"Path": path, "Content": "x"}}},
            now=wednesday_10am,
            repo_root=tmp_path,
        )
        assert res["decision"] == "deny", f"Expected deny for {path}"

    # run_command writing to AGENTS.md during freeze -> deny
    res_cmd = guard_mcp.evaluate_hook(
        {
            "toolCall": {
                "name": "run_command",
                "args": {"CommandLine": "Set-Content -Path AGENTS.md -Value 'hack'"},
            }
        },
        now=wednesday_10am,
        repo_root=tmp_path,
    )
    assert res_cmd["decision"] == "deny"

    # Sunday 18:15 America/Santiago -> allow
    for path in protected_paths:
        res = guard_mcp.evaluate_hook(
            {"toolCall": {"name": "write_file", "args": {"Path": path, "Content": "x"}}},
            now=sunday_615pm,
            repo_root=tmp_path,
        )
        assert res["decision"] == "allow", f"Expected allow on Sunday 18:15 for {path}"

    # Config freeze disabled on Wednesday 10:00 -> allow
    _write_state(tmp_path, config_freeze_enabled=False)
    for path in protected_paths:
        res = guard_mcp.evaluate_hook(
            {"toolCall": {"name": "write_file", "args": {"Path": path, "Content": "x"}}},
            now=wednesday_10am,
            repo_root=tmp_path,
        )
        assert res["decision"] == "allow", f"Expected allow when freeze disabled for {path}"


def test_guard_mcp_cli_stdin_stdout() -> None:
    payload = json.dumps(
        {
            "toolCall": {
                "name": "call_mcp_tool",
                "args": {
                    "ServerName": "google-tasks",
                    "ToolName": "delete_task",
                    "Arguments": {"task": "abc"},
                },
            }
        }
    )
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / ".agents" / "guard_mcp.py")],
        input=payload,
        text=True,
        capture_output=True,
        cwd=str(REPO_ROOT / ".agents"),
    )
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    assert out["decision"] == "force_ask"


def test_scan_changes_lifecycle(tmp_path: Path) -> None:
    actual = tmp_path / "courses" / "ICS2122" / "raw" / "actual"
    otros = tmp_path / "courses" / "ICS2122" / "raw" / "otros_semestres"
    vault = tmp_path / "vault_solutions" / "ICS2122"
    respaldo = tmp_path / "Respaldo"
    for d in (actual, otros, vault, respaldo):
        d.mkdir(parents=True, exist_ok=True)

    f1 = actual / "guia1.pdf"
    f2 = otros / "pauta_old.pdf"
    f_dup = vault / "guia1_copy.pdf"
    f_respaldo = respaldo / "ignored.pdf"

    f1.write_bytes(b"identical-content-12345")
    f2.write_bytes(b"old-exam-content")
    f_dup.write_bytes(b"identical-content-12345")
    f_respaldo.write_bytes(b"must-never-be-scanned")

    manifest_path = tmp_path / "state" / "file_manifest.json"
    rep1 = scan_changes.scan_changes(root=tmp_path, manifest_path=manifest_path)

    assert sorted(rep1["new"]) == [
        "courses/ICS2122/raw/actual/guia1.pdf",
        "courses/ICS2122/raw/otros_semestres/pauta_old.pdf",
        "vault_solutions/ICS2122/guia1_copy.pdf",
    ]
    assert rep1["modified"] == []
    assert rep1["deleted"] == []
    assert len(rep1["duplicates"]) == 1
    assert sorted(rep1["duplicates"][0]["paths"]) == [
        "courses/ICS2122/raw/actual/guia1.pdf",
        "vault_solutions/ICS2122/guia1_copy.pdf",
    ]
    assert all("Respaldo" not in p for p in rep1["new"])
    assert manifest_path.is_file()

    # Modify f1, delete f2
    f1.write_bytes(b"updated-content-99999")
    f2.unlink()

    rep2 = scan_changes.scan_changes(root=tmp_path, manifest_path=manifest_path)
    assert rep2["new"] == []
    assert rep2["modified"] == ["courses/ICS2122/raw/actual/guia1.pdf"]
    assert rep2["deleted"] == ["courses/ICS2122/raw/otros_semestres/pauta_old.pdf"]
    assert rep2["duplicates"] == []

    # CLI --course and --json verification
    proc_cli = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "scan_changes.py"),
            "--root",
            str(tmp_path),
            "--manifest",
            str(manifest_path),
            "--course",
            "ICS2122",
            "--json",
        ],
        capture_output=True,
        text=True,
    )
    assert proc_cli.returncode == 0, proc_cli.stderr
    cli_data = json.loads(proc_cli.stdout)
    assert cli_data["course"] == "ICS2122"
    assert cli_data["total_scanned"] == 2


def test_compile_pdf_success_and_qa_failure(tmp_path: Path) -> None:
    script = REPO_ROOT / "scripts" / "compile_pdf.py"

    good_md = tmp_path / "notes.md"
    good_md.write_text(
        "# Modelos Estocasticos\n\n"
        "Condicion de estabilidad: $rho <= 0.80$ y $\\rho \\le 0.80$ para cola $M/M/1$.\n\n"
        "$$\\frac{a}{b} + \\nabla \\phi$$\n\n"
        "| Variable | Significado | Valor |\n"
        "| :--- | :---: | ---: |\n"
        "| `$\\rho$` | Utilizacion | `0.80` |\n"
        "| $\\lambda$ | Tasa de llegada | 4.0 |\n\n"
        "- Punto 1 con **negrita** y *cursiva*\n"
        "  - Subpunto anidado\n",
        encoding="utf-8",
    )
    out_pdf = tmp_path / "notes.pdf"
    proc_ok = subprocess.run(
        [
            sys.executable,
            str(script),
            "--input",
            str(good_md),
            "--output",
            str(out_pdf),
            "--keep-typ",
        ],
        capture_output=True,
        text=True,
    )
    assert proc_ok.returncode == 0, proc_ok.stderr
    assert out_pdf.is_file()
    assert out_pdf.stat().st_size > 1024
    assert out_pdf.with_suffix(".typ").is_file()

    # --wiki mode combining 00_*.md..04_*.md
    wiki_dir = tmp_path / "wiki"
    wiki_dir.mkdir()
    (wiki_dir / "00_index.md").write_text("# Index\n\nOverview.\n", encoding="utf-8")
    (wiki_dir / "04_summary.md").write_text("# Summary\n\nDone: $\\sum_{i=1}^n x_i$.\n", encoding="utf-8")
    wiki_pdf = tmp_path / "wiki.pdf"
    proc_wiki = subprocess.run(
        [
            sys.executable,
            str(script),
            "--wiki",
            str(wiki_dir),
            "--output",
            str(wiki_pdf),
            "--title",
            "Wiki Bundle",
        ],
        capture_output=True,
        text=True,
    )
    assert proc_wiki.returncode == 0, proc_wiki.stderr
    assert wiki_pdf.is_file() and wiki_pdf.stat().st_size > 1024

    # Broken LaTeX must fail with non-zero exit code
    bad_md = tmp_path / "broken.md"
    bad_md.write_text(
        "# Broken Math\n\n\\begin{broken} x \\end{broken}\n",
        encoding="utf-8",
    )
    bad_pdf = tmp_path / "broken.pdf"
    proc_bad = subprocess.run(
        [
            sys.executable,
            str(script),
            "--input",
            str(bad_md),
            "--output",
            str(bad_pdf),
        ],
        capture_output=True,
        text=True,
    )
    assert proc_bad.returncode != 0
