"""PreToolUse governance hook for academic-ops."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

DEFAULT_PRIMARY_CALENDAR = "brasch2000@gmail.com"

_WRITE_CMD_RE = re.compile(
    r"(?i)(\bset-content\b|\bout-file\b|\badd-content\b|\bremove-item\b|"
    r"\bmove-item\b|\bcopy-item\b|\bnew-item\b|>>?|\bsed\s+|"
    r"\bpython[^\r\n]*?(?:\bopen\s*\(|write_text|write_bytes|\.write\s*\())"
)
_PROTECTED_CMD_PATH_RE = re.compile(
    r"(?i)(\.agents|agents\.md|gemini\.md|docs[/\\]wiki|\.gemini)"
)

_KNOWN_MCP_TOOLS = (
    "create_event",
    "update_event",
    "delete_event",
    "delete_task",
)


def _santiago_tz() -> timezone | ZoneInfo:
    try:
        return ZoneInfo("America/Santiago")
    except Exception:
        return timezone(timedelta(hours=-3))


def _load_state(repo_root: Path) -> dict[str, Any]:
    state_path = repo_root / "state" / "semester_state.json"
    if not state_path.is_file():
        return {}
    try:
        data = json.loads(state_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _extract_tool_call(payload: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    tool_call = payload.get("toolCall")
    if isinstance(tool_call, dict):
        name = str(tool_call.get("name") or "")
        args = tool_call.get("args")
        return name, args if isinstance(args, dict) else {}

    name = str(payload.get("tool_name") or payload.get("name") or "")
    args = payload.get("arguments") or payload.get("args") or payload.get("tool_input")
    return name, args if isinstance(args, dict) else {}


def _unpack_mcp(tool_name: str, args: dict[str, Any]) -> tuple[str | None, dict[str, Any]]:
    if tool_name == "call_mcp_tool":
        mcp_tool = args.get("ToolName") or args.get("tool_name")
        mcp_args = args.get("Arguments") or args.get("arguments") or {}
        if isinstance(mcp_args, str):
            try:
                mcp_args = json.loads(mcp_args)
            except Exception:
                mcp_args = {}
        return (str(mcp_tool) if mcp_tool else None), (
            mcp_args if isinstance(mcp_args, dict) else {}
        )

    if tool_name.startswith("mcp_"):
        for known in _KNOWN_MCP_TOOLS:
            if tool_name.endswith(f"_{known}"):
                mcp_args = args.get("Arguments") if isinstance(args.get("Arguments"), dict) else args
                return known, mcp_args
        parts = tool_name[4:].split("_", 1)
        mcp_tool = parts[1] if len(parts) == 2 else parts[0]
        mcp_args = args.get("Arguments") if isinstance(args.get("Arguments"), dict) else args
        return mcp_tool, mcp_args

    return None, {}


def _get_read_only_calendars(state: dict[str, Any]) -> set[str]:
    calendars = state.get("calendars")
    if not isinstance(calendars, dict):
        return set()
    read_only = calendars.get("read_only")
    if isinstance(read_only, dict):
        return {str(v).strip() for v in read_only.values() if v}
    if isinstance(read_only, (list, tuple, set)):
        return {str(v).strip() for v in read_only if v}
    return set()


def _is_in_freeze_window(now: datetime | None) -> bool:
    tz = _santiago_tz()
    if now is None:
        dt = datetime.now(tz)
    elif now.tzinfo is None:
        dt = now.replace(tzinfo=tz)
    else:
        dt = now.astimezone(tz)
    return dt.weekday() < 6 or (dt.weekday() == 6 and dt.hour < 18)


def _is_protected_freeze_path(raw_path: str) -> bool:
    if not raw_path:
        return False
    candidates = {
        raw_path.replace("\\", "/").lower(),
        str(Path(raw_path).expanduser()).replace("\\", "/").lower(),
    }
    for norm in candidates:
        clean = norm.rstrip("/")
        if (
            clean == ".agents"
            or clean.startswith(".agents/")
            or "/.agents/" in norm
            or clean.endswith("/.agents")
        ):
            return True
        if (
            clean == ".gemini"
            or clean.startswith(".gemini/")
            or "/.gemini/" in norm
            or clean.endswith("/.gemini")
        ):
            return True
        if (
            clean == "docs/wiki"
            or clean.startswith("docs/wiki/")
            or "/docs/wiki/" in norm
            or clean.endswith("/docs/wiki")
        ):
            return True
        if clean == "agents.md" or clean.endswith("/agents.md"):
            return True
        if clean == "gemini.md" or clean.endswith("/gemini.md"):
            return True
    return False


def _resolve_target_path(raw_path: str, repo_root: Path) -> Path:
    path = Path(raw_path).expanduser()
    if not path.is_absolute():
        path = repo_root / path
    return path


def evaluate_hook(
    payload: dict[str, Any],
    now: datetime | None = None,
    repo_root: Path | None = None,
) -> dict[str, str]:
    """Evaluate PreToolUse governance rules against a hook payload."""
    root = repo_root if repo_root is not None else Path(__file__).resolve().parent.parent
    state = _load_state(root)

    tool_name, args = _extract_tool_call(payload)
    mcp_tool, mcp_args = _unpack_mcp(tool_name, args)

    if mcp_tool is not None:
        read_only_cals = _get_read_only_calendars(state)

        if mcp_tool in {"create_event", "update_event", "delete_event"}:
            raw_cal = mcp_args.get("calendarId")
            cal_id = str(raw_cal).strip() if raw_cal and str(raw_cal).strip() else DEFAULT_PRIMARY_CALENDAR
            if cal_id in read_only_cals:
                return {
                    "decision": "deny",
                    "reason": f"Calendar '{cal_id}' is read-only; '{mcp_tool}' is blocked.",
                }

        if mcp_tool == "create_event":
            description = mcp_args.get("description") or ""
            if "wbs_id:" not in str(description):
                return {
                    "decision": "deny",
                    "reason": "Calendar event creation requires 'wbs_id:' in description.",
                }

        if mcp_tool in {"delete_event", "delete_task"}:
            return {
                "decision": "force_ask",
                "reason": f"Destructive operation '{mcp_tool}' requires explicit confirmation.",
            }

        return {"decision": "allow"}

    if tool_name in {"write_file", "edit_file"}:
        raw_path = str(args.get("Path") or args.get("path") or args.get("TargetFile") or "").strip()
        norm_raw = raw_path.replace("\\", "/")

        if norm_raw.lower().endswith("04_error_log.md"):
            if tool_name == "edit_file":
                return {
                    "decision": "deny",
                    "reason": "04_error_log.md is protected against edits.",
                }
            target_path = _resolve_target_path(raw_path, root)
            if target_path.exists():
                return {
                    "decision": "deny",
                    "reason": "04_error_log.md already exists and cannot be overwritten.",
                }

        if state.get("config_freeze_enabled", False) and _is_in_freeze_window(now):
            if _is_protected_freeze_path(raw_path):
                return {
                    "decision": "deny",
                    "reason": f"Config Freeze active (Mon 00:00-Sun 17:59 America/Santiago): '{raw_path}' is protected.",
                }

    elif tool_name == "run_command":
        if state.get("config_freeze_enabled", False) and _is_in_freeze_window(now):
            cmd = str(args.get("CommandLine") or args.get("command") or args.get("cmd") or "")
            if _WRITE_CMD_RE.search(cmd) and _PROTECTED_CMD_PATH_RE.search(cmd):
                return {
                    "decision": "deny",
                    "reason": "Config Freeze active: modifying protected configuration paths via shell is blocked.",
                }

    return {"decision": "allow"}


def main() -> int:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            print(json.dumps({"decision": "allow"}))
            return 0
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            print(json.dumps({"decision": "allow"}))
            return 0
        decision = evaluate_hook(payload)
        print(json.dumps(decision))
    except Exception:
        print(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
