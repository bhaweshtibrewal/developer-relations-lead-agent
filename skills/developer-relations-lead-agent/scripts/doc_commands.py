#!/usr/bin/env python3
"""List every shell command in Markdown docs as a numbered run list with file and line.

    python3 doc_commands.py docs/                 table to stdout (Markdown), ready to fill in
    python3 doc_commands.py docs/ README.md --tsv  tab-separated: number, file, line, command

Reads fenced blocks tagged bash, sh, shell, zsh or console. In console blocks only lines that start with "$ " count;
the rest is output. Lines ending in a backslash are joined. Comment lines are skipped. A block whose fence line is
directly preceded by <!-- no-run --> (blank lines allowed between) is skipped. Untagged blocks are skipped unless
--include-untagged is given. Standard library only. Reads files, writes nothing.
"""
import argparse
import pathlib
import re
import sys

SHELL_TAGS = {"bash", "sh", "shell", "zsh", "console"}
FENCE = re.compile(r"^\s*(```+|~~~+)\s*([\w+-]*)")
NO_RUN = "<!-- no-run -->"
SUFFIXES = {".md", ".mdx", ".markdown"}


def commands_in(text, include_untagged=False):
    """Yield (line_number, command) for every runnable command in one Markdown text."""
    lines = text.splitlines()
    i, out = 0, []
    while i < len(lines):
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, tag = m.group(1), m.group(2).lower()
        prev = i - 1
        while prev >= 0 and not lines[prev].strip():
            prev -= 1
        skip = prev >= 0 and lines[prev].strip() == NO_RUN
        wanted = tag in SHELL_TAGS or (include_untagged and tag == "")
        j = i + 1
        pending, start = "", None
        while j < len(lines) and not lines[j].strip().startswith(fence[:3]):
            raw = lines[j]
            if wanted and not skip:
                s = raw.strip()
                if tag == "console":
                    if not s.startswith("$ ") and not pending:
                        j += 1
                        continue
                    s = s[2:] if s.startswith("$ ") else s
                else:
                    s = s[2:] if s.startswith("$ ") else s
                if not pending and (not s or s.startswith("#")):
                    j += 1
                    continue
                if start is None:
                    start = j + 1
                if s.endswith("\\"):
                    pending += s[:-1].rstrip() + " "
                else:
                    out.append((start, (pending + s).strip()))
                    pending, start = "", None
            j += 1
        if pending:
            out.append((start, pending.strip()))
        i = j + 1
    return out


def collect(paths, include_untagged=False):
    rows = []
    files = []
    for p in map(pathlib.Path, paths):
        if p.is_dir():
            files += sorted(f for f in p.rglob("*") if f.suffix.lower() in SUFFIXES and f.is_file())
        elif p.is_file():
            files.append(p)
        else:
            raise FileNotFoundError(str(p))
    for f in files:
        for line, cmd in commands_in(f.read_text(encoding="utf-8", errors="replace"), include_untagged):
            rows.append((str(f), line, cmd))
    return rows


def render(rows, tsv=False):
    if tsv:
        return "".join(f"{n}\t{f}\t{line}\t{cmd}\n" for n, (f, line, cmd) in enumerate(rows, 1))
    out = ["| # | File:line | Command | Result (pass / fail / not run: reason) | Fix or bug link |",
           "|---|---|---|---|---|"]
    for n, (f, line, cmd) in enumerate(rows, 1):
        safe = cmd.replace("|", "\\|")
        out.append(f"| {n} | {f}:{line} | `{safe}` | | |")
    out.append("")
    out.append(f"{len(rows)} command(s). Run each in a clean container against a test account. Never real keys.")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="+", help="Markdown files or folders")
    ap.add_argument("--tsv", action="store_true", help="tab-separated output instead of a Markdown table")
    ap.add_argument("--include-untagged", action="store_true", help="also read fenced blocks with no language tag")
    a = ap.parse_args(argv)
    try:
        rows = collect(a.paths, a.include_untagged)
    except OSError as e:
        print(f"doc_commands: no such file or folder: {e}", file=sys.stderr)
        return 2
    sys.stdout.write(render(rows, a.tsv))
    return 0


if __name__ == "__main__":
    sys.exit(main())
