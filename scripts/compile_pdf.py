"""Compile Markdown or Typst academic documents to verified PDFs via Typst."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable

TEMPLATE_PATH = Path(__file__).resolve().parent / "templates" / "academic_base.typ"

_SIMPLE_MATH_SYMBOLS: dict[str, str] = {
    "le": "<=",
    "leq": "<=",
    "ge": ">=",
    "geq": ">=",
    "neq": "!=",
    "ne": "!=",
    "approx": "approx",
    "equiv": "equiv",
    "sim": "tilde.op",
    "times": "times",
    "cdot": "dot",
    "div": "div",
    "pm": "plus.minus",
    "mp": "minus.plus",
    "rightarrow": "->",
    "to": "->",
    "leftarrow": "<-",
    "gets": "<-",
    "leftrightarrow": "<->",
    "Rightarrow": "=>",
    "implies": "=>",
    "Leftrightarrow": "<=>",
    "iff": "<=>",
    "infty": "infinity",
    "circ": "degree",
    "degree": "degree",
    "mid": "bar.v",
    "parallel": "bar.v.double",
    "nabla": "nabla",
    "partial": "partial",
    "sum": "sum",
    "prod": "product",
    "int": "integral",
    "in": "in",
    "notin": "in.not",
    "subset": "subset",
    "subseteq": "subset.eq",
    "supset": "supset",
    "supseteq": "supset.eq",
    "cup": "union",
    "cap": "inter",
    "emptyset": "emptyset",
    "forall": "forall",
    "exists": "exists",
    "land": "and",
    "lor": "or",
    "neg": "not",
    "lnot": "not",
    "ldots": "...",
    "cdots": "...",
    "dots": "...",
    "quad": "quad",
    "qquad": "wide",
    "alpha": "alpha",
    "beta": "beta",
    "gamma": "gamma",
    "delta": "delta",
    "epsilon": "epsilon",
    "varepsilon": "epsilon.alt",
    "zeta": "zeta",
    "eta": "eta",
    "theta": "theta",
    "vartheta": "theta.alt",
    "iota": "iota",
    "kappa": "kappa",
    "lambda": "lambda",
    "mu": "mu",
    "nu": "nu",
    "xi": "xi",
    "pi": "pi",
    "rho": "rho",
    "sigma": "sigma",
    "tau": "tau",
    "upsilon": "upsilon",
    "phi": "phi",
    "varphi": "phi.alt",
    "chi": "chi",
    "psi": "psi",
    "omega": "omega",
    "Gamma": "Gamma",
    "Delta": "Delta",
    "Theta": "Theta",
    "Lambda": "Lambda",
    "Xi": "Xi",
    "Pi": "Pi",
    "Sigma": "Sigma",
    "Upsilon": "Upsilon",
    "Phi": "Phi",
    "Psi": "Psi",
    "Omega": "Omega",
    "sin": "sin",
    "cos": "cos",
    "tan": "tan",
    "cot": "cot",
    "sec": "sec",
    "csc": "csc",
    "arcsin": "arcsin",
    "arccos": "arccos",
    "arctan": "arctan",
    "sinh": "sinh",
    "cosh": "cosh",
    "tanh": "tanh",
    "log": "log",
    "ln": "ln",
    "exp": "exp",
    "min": "min",
    "max": "max",
    "lim": "lim",
    "sup": "sup",
    "inf": "inf",
    "det": "det",
    "dim": "dim",
    "arg": "arg",
    "deg": "deg",
    "Pr": "Pr",
}

_ONE_ARG_FUNCS: dict[str, str] = {
    "sqrt": "sqrt",
    "hat": "hat",
    "bar": "overline",
    "overline": "overline",
    "underline": "underline",
    "tilde": "tilde",
    "vec": "arrow",
    "dot": "dot",
    "ddot": "dot.double",
    "mathbf": "bold",
    "boldsymbol": "bold",
    "mathrm": "upright",
    "operatorname": "upright",
    "mathit": "italic",
    "mathcal": "cal",
    "mathbb": "bb",
}

_TWO_ARG_FUNCS: dict[str, str] = {
    "frac": "frac",
    "dfrac": "frac",
    "tfrac": "frac",
    "binom": "binom",
}

_TEXT_COMMANDS = {"text", "textrm", "mbox", "textbf"}

_QA_FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (r"\begin{", re.compile(r"\\begin\{")),
    (r"\end{", re.compile(r"\\end\{")),
    (r"\frac", re.compile(r"\\frac\b")),
    (r"\nabla", re.compile(r"\\nabla\b")),
    (r"\sum", re.compile(r"\\sum\b")),
    (r"\int", re.compile(r"\\int\b")),
    (r"\le", re.compile(r"\\leq?\b")),
    (r"\ge", re.compile(r"\\geq?\b")),
    (r"\rightarrow", re.compile(r"\\rightarrow\b")),
    (r"??", re.compile(r"\?\?")),
]


def _read_braced_group(src: str, pos: int) -> tuple[str, int] | None:
    n = len(src)
    while pos < n and src[pos].isspace():
        pos += 1
    if pos >= n:
        return None
    if src[pos] != "{":
        # Single token fallback (e.g. \frac12)
        return src[pos], pos + 1
    depth = 0
    start = pos + 1
    i = pos
    while i < n:
        ch = src[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return src[start:i], i + 1
        i += 1
    return None


def latex_to_typst_math(expr: str) -> str:
    """Translate common LaTeX math expressions into valid Typst math syntax."""
    out: list[str] = []
    i = 0
    n = len(expr)

    while i < n:
        ch = expr[i]
        if ch == "\\":
            if i + 1 >= n:
                out.append("\\")
                i += 1
                continue
            nxt = expr[i + 1]
            if nxt in {",", ";", ":", " "}:
                out.append(" thin " if nxt == "," else " ")
                i += 2
                continue
            if nxt in {"{", "}"}:
                out.append("\\" + nxt)
                i += 2
                continue
            if nxt == "%":
                out.append("\\%")
                i += 2
                continue
            if nxt == "\\":
                out.append(" \\ ")
                i += 2
                continue

            m = re.match(r"[A-Za-z]+", expr[i + 1 :])
            if not m:
                out.append(ch)
                i += 1
                continue

            cmd = m.group(0)
            after_cmd = i + 1 + len(cmd)

            if cmd in {"left", "right"}:
                # Skip \left / \right modifier and emit delimiter cleanly
                j = after_cmd
                while j < n and expr[j].isspace():
                    j += 1
                if j < n and expr[j] == ".":
                    i = j + 1
                    continue
                i = after_cmd
                continue

            if cmd in {"begin", "end"}:
                # Intentionally preserve \begin{...} / \end{...} so QA flags unsupported blocks
                out.append("\\" + cmd)
                i = after_cmd
                continue

            if cmd in _TWO_ARG_FUNCS:
                arg1 = _read_braced_group(expr, after_cmd)
                if arg1 is not None:
                    a1, pos1 = arg1
                    arg2 = _read_braced_group(expr, pos1)
                    if arg2 is not None:
                        a2, pos2 = arg2
                        t1 = latex_to_typst_math(a1).strip()
                        t2 = latex_to_typst_math(a2).strip()
                        out.append(f"{_TWO_ARG_FUNCS[cmd]}({t1}, {t2})")
                        i = pos2
                        continue

            if cmd in _ONE_ARG_FUNCS:
                arg = _read_braced_group(expr, after_cmd)
                if arg is not None:
                    inner, pos = arg
                    t_inner = latex_to_typst_math(inner).strip()
                    out.append(f"{_ONE_ARG_FUNCS[cmd]}({t_inner})")
                    i = pos
                    continue

            if cmd in _TEXT_COMMANDS:
                arg = _read_braced_group(expr, after_cmd)
                if arg is not None:
                    inner, pos = arg
                    escaped = inner.replace('"', '\\"')
                    out.append(f'"{escaped}"')
                    i = pos
                    continue

            if cmd in _SIMPLE_MATH_SYMBOLS:
                out.append(_SIMPLE_MATH_SYMBOLS[cmd])
                if after_cmd < n and expr[after_cmd].isalnum():
                    out.append(" ")
                i = after_cmd
                continue

            # Unknown LaTeX command: preserve backslash so QA catches unrendered tokens
            out.append("\\" + cmd)
            i = after_cmd
            continue

        if ch in {"_", "^"}:
            out.append(ch)
            grp = _read_braced_group(expr, i + 1)
            if grp is not None and i + 1 < n:
                j = i + 1
                while j < n and expr[j].isspace():
                    j += 1
                if j < n and expr[j] == "{":
                    inner, pos = grp
                    t_inner = latex_to_typst_math(inner).strip()
                    out.append(f"({t_inner})")
                    i = pos
                    continue
            i += 1
            continue

        if ch == "{":
            grp = _read_braced_group(expr, i)
            if grp is not None:
                inner, pos = grp
                out.append(f"({latex_to_typst_math(inner).strip()})")
                i = pos
                continue

        out.append(ch)
        i += 1

    result = "".join(out)
    result = re.sub(r"[ \t]{2,}", " ", result)
    return result.strip()


def _escape_typst_prose(text: str) -> str:
    replacements = {
        "\\": "\\\\",
        "#": "\\#",
        "<": "\\<",
        ">": "\\>",
        "@": "\\@",
        "*": "\\*",
        "_": "\\_",
        "$": "\\$",
        "[": "\\[",
        "]": "\\]",
    }
    return "".join(replacements.get(ch, ch) for ch in text)


def _escape_typst_string(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def _find_matching_inline_dollar(text: str, start: int) -> int:
    """Return index of closing inline '$' or -1 if start is not inline math."""
    n = len(text)
    if start + 1 >= n:
        return -1
    if text[start + 1] == "$" or text[start + 1].isspace():
        return -1
    # Heuristic: '$50' or '$100.00' without a closing '$' is currency
    i = start + 1
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "$":
            if i == start + 1:
                return -1
            if text[i - 1].isspace():
                return -1
            if i + 1 < n and text[i + 1].isdigit():
                return -1
            return i
        i += 1
    return -1


def _convert_inline(text: str) -> str:
    tokens: list[str] = []

    def _stash(value: str) -> str:
        idx = len(tokens)
        tokens.append(value)
        return f"\x00TOK{idx}\x00"

    # 1. Inline code spans
    def _replace_code(m: re.Match[str]) -> str:
        code = m.group(1)
        if "`" in code:
            return _stash(f'#raw("{_escape_typst_string(code)}")')
        return _stash(f"`{code}`")

    work = re.sub(r"`([^`\n]+)`", _replace_code, text)

    # 2. Inline math spans ($...$)
    buf: list[str] = []
    i = 0
    while i < len(work):
        if work[i] == "\\" and i + 1 < len(work) and work[i + 1] == "$":
            buf.append("\\$")
            i += 2
            continue
        if work[i] == "$":
            end = _find_matching_inline_dollar(work, i)
            if end != -1:
                math_src = work[i + 1 : end]
                typ_math = latex_to_typst_math(math_src)
                buf.append(_stash(f"${typ_math}$"))
                i = end + 1
                continue
        buf.append(work[i])
        i += 1
    work = "".join(buf)

    # 3. Markdown links [label](url)
    def _replace_link(m: re.Match[str]) -> str:
        label_raw, url = m.group(1), m.group(2).strip()
        label_typ = _convert_inline_formatting(label_raw, _stash)
        return _stash(f'#link("{_escape_typst_string(url)}")[{label_typ}]')

    work = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _replace_link, work)

    # 4. Bold / italic & prose escaping
    work = _convert_inline_formatting(work, _stash)

    # Restore placeholders (recursively in case links/formatting nested)
    prev = None
    while prev != work:
        prev = work
        work = re.sub(r"\x00TOK(\d+)\x00", lambda m: tokens[int(m.group(1))], work)
    return work


def _convert_inline_formatting(text: str, stash: Callable[[str], str]) -> str:
    # Bold (**...**)
    def _bold(m: re.Match[str]) -> str:
        inner = _convert_inline_formatting(m.group(1), stash)
        return stash(f"*{inner}*")

    work = re.sub(r"\*\*(.+?)\*\*", _bold, text)
    work = re.sub(r"__(.+?)__", _bold, work)

    # Italic (*...* or _..._ on boundaries)
    def _italic(m: re.Match[str]) -> str:
        inner = _convert_inline_formatting(m.group(1), stash)
        return stash(f"_{inner}_")

    work = re.sub(r"(?<!\*)\*([^\s*][^*]*?[^\s*]|[^\s*])\*(?!\*)", _italic, work)
    work = re.sub(r"(?<![\w])_([^\s_][^_]*?[^\s_]|[^\s_])_(?![\w])", _italic, work)

    # Escape plain prose segments while leaving \x00TOK...\x00 intact
    parts = re.split(r"(\x00TOK\d+\x00)", work)
    escaped_parts = [
        part if re.fullmatch(r"\x00TOK\d+\x00", part) else _escape_typst_prose(part)
        for part in parts
    ]
    return "".join(escaped_parts)


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    cur: list[str] = []
    i = 0
    while i < len(stripped):
        if stripped[i] == "\\" and i + 1 < len(stripped) and stripped[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if stripped[i] == "|":
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(stripped[i])
        i += 1
    cells.append("".join(cur).strip())
    return cells


def _is_table_separator(line: str) -> list[str] | None:
    if "|" not in line:
        return None
    cells = _split_table_row(line)
    if not cells:
        return None
    aligns: list[str] = []
    for cell in cells:
        c = cell.strip()
        if not re.fullmatch(r":?-{3,}:?", c):
            return None
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def markdown_to_typst_body(md_text: str) -> str:
    """Convert Markdown text into Typst body markup."""
    lines = md_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Fenced code block
        fence_match = re.match(r"^(`{3,}|~{3,})\s*([A-Za-z0-9_+-]*)\s*$", stripped)
        if fence_match:
            fence_char = fence_match.group(1)[0]
            fence_len = len(fence_match.group(1))
            lang = fence_match.group(2)
            code_lines: list[str] = []
            i += 1
            while i < n:
                if re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}\s*$", lines[i]):
                    i += 1
                    break
                code_lines.append(lines[i])
                i += 1
            code_body = "\n".join(code_lines)
            max_ticks = max((len(m.group(0)) for m in re.finditer(r"`+", code_body)), default=2)
            ticks = "`" * max(3, max_ticks + 1)
            out.append(f"{ticks}{lang}\n{code_body}\n{ticks}")
            continue

        # Display math block $$ ... $$
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                inner = stripped[2:-2].strip()
                out.append(f"$ {latex_to_typst_math(inner)} $")
                i += 1
                continue
            math_lines = [stripped[2:]]
            i += 1
            while i < n:
                cur_s = lines[i].strip()
                if cur_s.endswith("$$"):
                    math_lines.append(cur_s[:-2])
                    i += 1
                    break
                math_lines.append(lines[i])
                i += 1
            inner = "\n".join(math_lines).strip()
            out.append(f"$ {latex_to_typst_math(inner)} $")
            continue

        # Blank line
        if not stripped:
            out.append("")
            i += 1
            continue

        # Explicit page break directive
        if stripped == "<!-- pagebreak -->":
            out.append("#pagebreak()")
            i += 1
            continue

        # Non-breakable block directive
        if stripped == "<!-- keep-start -->":
            keep_lines: list[str] = []
            i += 1
            while i < n and lines[i].strip() != "<!-- keep-end -->":
                keep_lines.append(lines[i])
                i += 1
            if i < n and lines[i].strip() == "<!-- keep-end -->":
                i += 1
            inner_typ = markdown_to_typst_body("\n".join(keep_lines))
            out.append(f"#block(breakable: false)[\n{inner_typ}\n]")
            continue

        if stripped == "<!-- keep-end -->":
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", stripped):
            out.append("#line(length: 100%, stroke: 0.5pt + luma(200))")
            i += 1
            continue

        # Headings
        h_match = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if h_match:
            level = len(h_match.group(1))
            heading_text = _convert_inline(h_match.group(2).strip())
            out.append(f"{'=' * level} {heading_text}")
            i += 1
            continue

        # GFM Table
        if "|" in line and i + 1 < n:
            aligns = _is_table_separator(lines[i + 1])
            if aligns is not None:
                headers = _split_table_row(line)
                col_count = max(len(headers), len(aligns))
                aligns = (aligns + ["left"] * col_count)[:col_count]
                headers = (headers + [""] * col_count)[:col_count]

                table_lines = [
                    "#table(",
                    f"  columns: {col_count},",
                    f"  align: ({', '.join(aligns)}),",
                    "  table.header(" + ", ".join(f"[{_convert_inline(h)}]" for h in headers) + "),",
                ]
                i += 2
                while i < n and lines[i].strip() and "|" in lines[i]:
                    row = (_split_table_row(lines[i]) + [""] * col_count)[:col_count]
                    table_lines.append("  " + ", ".join(f"[{_convert_inline(c)}]" for c in row) + ",")
                    i += 1
                table_lines.append(")")
                out.append("\n".join(table_lines))
                continue

        # Blockquote
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q = re.sub(r"^\s*>\s?", "", lines[i])
                quote_lines.append(q)
                i += 1
            inner_md = "\n".join(quote_lines)
            inner_typ = markdown_to_typst_body(inner_md)
            out.append(f"#quote(block: true)[\n{inner_typ}\n]")
            continue

        # Multiple-choice option block (at least 2 consecutive a)-d) bullets)
        mc_match = re.match(r"^\s*[-*+]\s+([a-dA-D]\))\s+(.*)$", line)
        if mc_match:
            mc_items: list[tuple[str, str]] = []
            j = i
            while j < n:
                m_opt = re.match(r"^\s*[-*+]\s+([a-dA-D]\))\s+(.*)$", lines[j])
                if not m_opt:
                    break
                mc_items.append((m_opt.group(1), m_opt.group(2).strip()))
                j += 1
            if len(mc_items) >= 2:
                grid_rows = ",\n    ".join(
                    f"[*{label}*], [{_convert_inline(body_text)}]"
                    for label, body_text in mc_items
                )
                out.append(
                    "#block(inset: (left: 10pt), above: 4pt, below: 6pt)[\n"
                    "  #grid(columns: (20pt, 1fr), row-gutter: 4pt, column-gutter: 4pt,\n"
                    f"    {grid_rows},\n"
                    "  )\n"
                    "]"
                )
                i = j
                continue

        # Lists (bullet or numbered)
        bullet_match = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
        num_match = re.match(r"^(\s*)\d+[.)]\s+(.*)$", line)
        if bullet_match or num_match:
            while i < n:
                cur = lines[i]
                b = re.match(r"^(\s*)[-*+]\s+(.*)$", cur)
                num = re.match(r"^(\s*)\d+[.)]\s+(.*)$", cur)
                if b:
                    indent_spaces = len(b.group(1).replace("\t", "  "))
                    level = indent_spaces // 2
                    out.append(f"{'  ' * level}- {_convert_inline(b.group(2))}")
                    i += 1
                elif num:
                    indent_spaces = len(num.group(1).replace("\t", "  "))
                    level = indent_spaces // 2
                    out.append(f"{'  ' * level}+ {_convert_inline(num.group(2))}")
                    i += 1
                else:
                    break
            continue

        # Paragraph lines
        para_lines: list[str] = []
        while i < n:
            cur = lines[i]
            cs = cur.strip()
            if (
                not cs
                or cs.startswith("#")
                or cs.startswith(">")
                or cs.startswith("$$")
                or re.match(r"^(`{3,}|~{3,})", cs)
                or re.match(r"^(\s*)[-*+]\s+", cur)
                or re.match(r"^(\s*)\d+[.)]\s+", cur)
                or cs in {"<!-- pagebreak -->", "<!-- keep-start -->", "<!-- keep-end -->"}
                or re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", cs)
                or ("|" in cur and i + 1 < n and _is_table_separator(lines[i + 1]) is not None)
            ):
                break
            para_lines.append(_convert_inline(cur.strip()))
            i += 1
        out.append(" ".join(para_lines))

    return "\n".join(out)


def _strip_raw_blocks(typ_source: str) -> str:
    """Remove fenced raw blocks and #raw(...) calls before QA token checks."""
    cleaned = re.sub(r"(`{3,})[^\n]*\n[\s\S]*?\1", "", typ_source)
    cleaned = re.sub(r"`[^`\n]*`", "", cleaned)
    cleaned = re.sub(r'#raw\("(?:\\.|[^"\\])*"\)', "", cleaned)
    return cleaned


def validate_typst_source(typ_source: str) -> list[str]:
    """Check generated Typst source for unrendered LaTeX or unbalanced math delimiters."""
    errors: list[str] = []
    checkable = _strip_raw_blocks(typ_source)

    for label, pattern in _QA_FORBIDDEN_PATTERNS:
        if pattern.search(checkable):
            errors.append(f"Unrendered/forbidden token detected in Typst source: {label}")

    no_escaped_dollars = checkable.replace("\\$", "")
    dollar_count = no_escaped_dollars.count("$")
    if dollar_count % 2 != 0:
        errors.append(f"Unbalanced '$' math delimiters in Typst source (count={dollar_count}).")

    return errors


def _validate_pdf_text_if_available(pdf_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        import pypdf  # type: ignore[import-not-found]
    except ImportError:
        return errors

    reader = pypdf.PdfReader(str(pdf_path))
    full_text = "\n".join(page.extract_text() or "" for page in reader.pages)
    for label, pattern in _QA_FORBIDDEN_PATTERNS:
        if pattern.search(full_text):
            errors.append(f"Broken token found in compiled PDF text: {label}")
    return errors


def _find_typst_exe() -> Path | None:
    which = shutil.which("typst")
    if which:
        return Path(which)
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        candidate = Path(local_app_data) / "Programs" / "typst" / "typst.exe"
        if candidate.is_file():
            return candidate
    return None


def _compile_typst_file(typ_path: Path, pdf_path: Path) -> None:
    typst_exe = _find_typst_exe()
    if typst_exe is not None:
        proc = subprocess.run(
            [str(typst_exe), "compile", str(typ_path), str(pdf_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Typst compilation failed:\n{proc.stderr or proc.stdout}")
        return

    import typst  # type: ignore[import-not-found]

    typst.compile(str(typ_path), output=str(pdf_path))


def _build_full_typst_document(body: str, title: str) -> str:
    template_src = TEMPLATE_PATH.read_text(encoding="utf-8")
    escaped_title = _escape_typst_string(title)
    return (
        f"{template_src}\n\n"
        f'#show: academic_doc.with(title: "{escaped_title}")\n\n'
        f"{body}\n"
    )


def _derive_title(md_files: list[Path], explicit_title: str | None) -> str:
    if explicit_title is not None:
        return explicit_title
    if len(md_files) == 1:
        for line in md_files[0].read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#\s+(.+)$", line.strip())
            if m:
                return m.group(1).strip()
        return md_files[0].stem.replace("_", " ").strip()
    return "Course Wiki"


def compile_to_pdf(
    output_pdf: Path,
    input_file: Path | None = None,
    wiki_dir: Path | None = None,
    title: str | None = None,
    keep_typ: bool = False,
) -> Path:
    """Convert Markdown (or compile Typst) to PDF and enforce mandatory QA checks."""
    if (input_file is None) == (wiki_dir is None):
        raise ValueError("Provide exactly one of input_file or wiki_dir.")

    output_pdf = output_pdf.resolve()
    output_pdf.parent.mkdir(parents=True, exist_ok=True)

    if wiki_dir is not None:
        wdir = wiki_dir.resolve()
        if not wdir.is_dir():
            raise FileNotFoundError(f"Wiki directory not found: {wdir}")
        md_files = sorted(
            p for p in wdir.glob("*.md") if re.match(r"^0[0-4]_", p.name)
        )
        if not md_files:
            md_files = sorted(wdir.glob("*.md"))
        if not md_files:
            raise FileNotFoundError(f"No markdown files found in wiki directory: {wdir}")

        doc_title = _derive_title(md_files, title)
        bodies = [markdown_to_typst_body(p.read_text(encoding="utf-8")) for p in md_files]
        combined_body = "\n\n#pagebreak()\n\n".join(bodies)
        typ_source = _build_full_typst_document(combined_body, doc_title)
        qa_source = combined_body
    else:
        assert input_file is not None
        src_path = input_file.resolve()
        if not src_path.is_file():
            raise FileNotFoundError(f"Input file not found: {src_path}")

        if src_path.suffix.lower() == ".typ":
            typ_source = src_path.read_text(encoding="utf-8")
            qa_source = typ_source
        else:
            md_text = src_path.read_text(encoding="utf-8")
            doc_title = _derive_title([src_path], title)
            md_lines = md_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
            first_idx = 0
            while first_idx < len(md_lines) and not md_lines[first_idx].strip():
                first_idx += 1
            if first_idx < len(md_lines) and re.match(r"^#\s+.+$", md_lines[first_idx].strip()):
                next_idx = first_idx + 1
                if next_idx < len(md_lines) and not md_lines[next_idx].strip():
                    next_idx += 1
                md_text = "\n".join(md_lines[:first_idx] + md_lines[next_idx:])
            body = markdown_to_typst_body(md_text)
            typ_source = _build_full_typst_document(body, doc_title)
            qa_source = body

    qa_errors = validate_typst_source(qa_source)
    if qa_errors:
        raise ValueError("QA validation failed:\n- " + "\n- ".join(qa_errors))

    with tempfile.TemporaryDirectory() as tmpdir:
        if input_file is not None and input_file.suffix.lower() == ".typ":
            typ_to_compile = input_file.resolve()
        else:
            typ_to_compile = Path(tmpdir) / f"{output_pdf.stem}.typ"
            typ_to_compile.write_text(typ_source, encoding="utf-8")

        if keep_typ and (input_file is None or input_file.suffix.lower() != ".typ"):
            kept_path = output_pdf.with_suffix(".typ")
            kept_path.write_text(typ_source, encoding="utf-8")

        _compile_typst_file(typ_to_compile, output_pdf)

    if not output_pdf.is_file() or output_pdf.stat().st_size <= 1024:
        raise RuntimeError(
            f"Compiled PDF missing or too small (<= 1024 bytes): {output_pdf}"
        )

    pdf_errors = _validate_pdf_text_if_available(output_pdf)
    if pdf_errors:
        raise ValueError("PDF QA validation failed:\n- " + "\n- ".join(pdf_errors))

    return output_pdf


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compile Markdown or Typst into verified PDF.")
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--input", type=Path, help="Input .md or .typ file.")
    src_group.add_argument("--wiki", type=Path, help="Directory containing 00_*.md..04_*.md.")
    parser.add_argument("--output", type=Path, required=True, help="Output PDF path.")
    parser.add_argument("--title", type=str, default=None, help="Document title override.")
    parser.add_argument("--keep-typ", action="store_true", help="Save generated .typ beside output PDF.")

    args = parser.parse_args(argv)
    try:
        out = compile_to_pdf(
            output_pdf=args.output,
            input_file=args.input,
            wiki_dir=args.wiki,
            title=args.title,
            keep_typ=args.keep_typ,
        )
        print(f"Compiled PDF successfully: {out} ({out.stat().st_size} bytes)")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
