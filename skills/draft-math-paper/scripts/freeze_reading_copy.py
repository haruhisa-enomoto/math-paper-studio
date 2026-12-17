#!/usr/bin/env python3
"""Freeze a LaTeX reading copy with compiled reference numbers from a .aux file.

Replaces \\eqref{key}, \\ref{key}, \\pageref{key}, and \\label{key} using the
compiled labels in a LaTeX .aux file while preserving exact 1-to-1 line numbers
with the source .tex file. This eliminates the TeX-label illusion (reviewers no
longer see semantic keys like \\eqref{eq:joinlift}, only the rendered number
(4.10) that a human PDF reader sees) while giving reviewers exact compiled
theorem, proposition, lemma, section, and equation numbers.

Usage:
    python3 freeze_reading_copy.py <input.tex> <output.tex> [--aux <file.aux>]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

NUMBERED_MATH_ENVS = ("equation", "align", "gather", "multline", "flalign", "eqnarray")
BEGIN_MATH_RE = re.compile(r"\\begin\{(" + "|".join(NUMBERED_MATH_ENVS) + r")\}")
END_MATH_RE = re.compile(r"\\end\{(" + "|".join(NUMBERED_MATH_ENVS) + r")\}")
CMD_RE = re.compile(r"\\(eqref|ref|pageref|label)\{([^}]+)\}")


def _read_braced(text: str, pos: int) -> tuple[str, int] | None:
    """Read a balanced {...} group starting at pos; return (content, next_pos)."""
    if pos >= len(text) or text[pos] != "{":
        return None
    depth = 0
    start = pos + 1
    i = pos
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start:i], i + 1
        i += 1
    return None


def _clean_num(raw: str) -> str:
    """Strip harmless TeX font/protection wrappers from a compiled label number."""
    s = raw.strip()
    s = re.sub(r"\\protect\s*", "", s)
    # Unwrap simple formatting wrappers like \textup{...}, \mathrm{...}, \textnormal{...}
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\\(?:textup|textnormal|mathrm|textrm|textbf|emph)\{([^{}]*)\}", r"\1", s)
        if s.startswith("{") and s.endswith("}"):
            inner = _read_braced(s, 0)
            if inner and inner[1] == len(s):
                s = inner[0].strip()
    return s


def parse_aux(aux_path: Path) -> dict[str, tuple[str, str]]:
    """Parse \\newlabel{key}{{num}{page}...} entries from a LaTeX .aux file."""
    text = aux_path.read_text(encoding="utf-8", errors="replace")
    labels: dict[str, tuple[str, str]] = {}
    idx = 0
    marker = "\\newlabel{"
    while True:
        pos = text.find(marker, idx)
        if pos == -1:
            break
        key_res = _read_braced(text, pos + len("\\newlabel"))
        if key_res is None:
            idx = pos + len(marker)
            continue
        key, after_key = key_res
        val_res = _read_braced(text, after_key)
        if val_res is None:
            idx = after_key
            continue
        val_content, after_val = val_res
        idx = after_val
        num_res = _read_braced(val_content, 0)
        if num_res is None:
            continue
        num_raw, after_num = num_res
        page_res = _read_braced(val_content, after_num)
        page_raw = page_res[0] if page_res else ""
        num = _clean_num(num_raw)
        page = _clean_num(page_raw)
        if num:
            labels[key] = (num, page)
    return labels


def _split_comment(line: str) -> tuple[str, str]:
    """Split a TeX line into (code, comment) at the first unescaped %."""
    i = 0
    while i < len(line):
        if line[i] == "\\" and i + 1 < len(line):
            i += 2
            continue
        if line[i] == "%":
            return line[:i], line[i:]
        i += 1
    return line, ""


def resolve_tex(tex_text: str, labels: dict[str, tuple[str, str]]) -> tuple[str, dict[str, int], list[str]]:
    """Resolve \\eqref, \\ref, \\pageref, and \\label line by line (1-to-1 lines)."""
    out_lines: list[str] = []
    counts = {"eqref": 0, "ref": 0, "pageref": 0, "label_eq": 0, "label_other": 0}
    unresolved: list[str] = []
    math_stack: list[str] = []
    # Pre-scan which numbered math environments already carry an explicit \tag{...}
    raw_lines = tex_text.splitlines(keepends=True)
    env_has_tag: set[int] = set()
    scan_stack: list[tuple[str, int]] = []
    for idx_line, line in enumerate(raw_lines):
        code_scan, _ = _split_comment(line.rstrip("\r\n"))
        for env in BEGIN_MATH_RE.findall(code_scan):
            scan_stack.append((env, idx_line))
        if scan_stack and re.search(r"\\tag\*?\{", code_scan):
            env_has_tag.add(scan_stack[-1][1])
        for env in END_MATH_RE.findall(code_scan):
            if scan_stack and scan_stack[-1][0] == env:
                scan_stack.pop()
            else:
                for k in range(len(scan_stack) - 1, -1, -1):
                    if scan_stack[k][0] == env:
                        scan_stack.pop(k)
                        break

    math_open_lines: list[tuple[str, int]] = []
    for idx_line, line in enumerate(raw_lines):
        ending = ""
        if line.endswith("\r\n"):
            core, ending = line[:-2], "\r\n"
        elif line.endswith("\n"):
            core, ending = line[:-1], "\n"
        else:
            core = line

        code, comment = _split_comment(core)

        # Update math environment stack before scanning commands on this line
        # (handles \begin{equation}\label{...} on the same line)
        opens = BEGIN_MATH_RE.findall(code)
        closes = END_MATH_RE.findall(code)
        for env in opens:
            math_stack.append(env)
            math_open_lines.append((env, idx_line))

        in_numbered_math = bool(math_stack)
        already_tagged = bool(math_open_lines and math_open_lines[-1][1] in env_has_tag)
        label_notes: list[str] = []

        def _replace(match: re.Match[str]) -> str:
            cmd, key = match.group(1), match.group(2)
            if key not in labels:
                if cmd in ("eqref", "ref", "pageref"):
                    unresolved.append(f"\\{cmd}{{{key}}}")
                return match.group(0)
            num, page = labels[key]
            if cmd == "eqref":
                counts["eqref"] += 1
                # Avoid double parentheses if num already wrapped
                return num if (num.startswith("(") and num.endswith(")")) else f"({num})"
            if cmd == "ref":
                counts["ref"] += 1
                return num
            if cmd == "pageref":
                counts["pageref"] += 1
                return page or match.group(0)
            if cmd == "label":
                if in_numbered_math:
                    counts["label_eq"] += 1
                    return "" if already_tagged else f"\\tag{{{num}}}"
                counts["label_other"] += 1
                label_notes.append(num)
                return ""
            return match.group(0)

        new_code = CMD_RE.sub(_replace, code)
        if label_notes:
            note_str = ", ".join(label_notes)
            if comment:
                comment = f"% [{note_str}] " + comment.lstrip("%").lstrip()
            else:
                comment = f" % [{note_str}]"

        for env in closes:
            if math_stack and math_stack[-1] == env:
                math_stack.pop()
                math_open_lines.pop()
            elif env in math_stack:
                math_stack.remove(env)
                for k in range(len(math_open_lines) - 1, -1, -1):
                    if math_open_lines[k][0] == env:
                        math_open_lines.pop(k)
                        break

        out_lines.append(new_code + comment + ending)

    return "".join(out_lines), counts, sorted(set(unresolved))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_tex", type=Path, help="Source .tex manuscript")
    parser.add_argument("output_tex", type=Path, help="Frozen reading-copy .tex path")
    parser.add_argument("--aux", type=Path, default=None, help="Compiled .aux file (defaults to <input>.aux if present)")
    args = parser.parse_args()

    src_text = args.input_tex.read_text(encoding="utf-8")
    aux_path = args.aux if args.aux is not None else args.input_tex.with_suffix(".aux")

    if not aux_path.exists():
        args.output_tex.parent.mkdir(parents=True, exist_ok=True)
        args.output_tex.write_text(src_text, encoding="utf-8")
        print(f"No .aux file at {aux_path}; copied raw TeX unchanged ({len(src_text.splitlines())} lines).", file=sys.stderr)
        return 0

    labels = parse_aux(aux_path)
    resolved_text, counts, unresolved = resolve_tex(src_text, labels)
    assert len(src_text.splitlines()) == len(resolved_text.splitlines()), "Line count mismatch!"

    args.output_tex.parent.mkdir(parents=True, exist_ok=True)
    args.output_tex.write_text(resolved_text, encoding="utf-8")
    print(
        f"Froze {args.output_tex} ({len(resolved_text.splitlines())} lines, 1-to-1 with source) using {aux_path}: "
        f"parsed {len(labels)} aux labels; resolved eqref={counts['eqref']}, ref={counts['ref']}, "
        f"pageref={counts['pageref']}, label(eq->tag)={counts['label_eq']}, label(other)={counts['label_other']}.",
        file=sys.stderr,
    )
    if unresolved:
        print(f"Unresolved keys ({len(unresolved)}): {', '.join(unresolved[:15])}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
