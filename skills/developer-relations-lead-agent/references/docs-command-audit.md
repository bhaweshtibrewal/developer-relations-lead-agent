# Docs command audit

## Collect every command

Run the script (standard library, read only):

```bash
python3 S/doc_commands.py docs/ README.md > audit/<date>/commands.md
```

It numbers each command with its file and line, joins backslash continuations, reads only the commands in console
blocks and skips any block marked with an HTML comment that reads `no-run` on the line before its fence. Use `--tsv` for a spreadsheet.

The same idea in a few lines, if the script is not available:

```python
import pathlib
import re

FENCE = re.compile(r"```(bash|sh|shell|console)?\n(.*?)```", re.S)
for p in sorted(pathlib.Path("docs").rglob("*.md*")):
    for i, m in enumerate(FENCE.finditer(p.read_text())):
        for line in m.group(2).splitlines():
            line = line.strip().lstrip("$ ").strip()
            if line and not line.startswith("#"):
                print(f"{p}\t{i}\t{line}")
```

Save the output as `audit/<date>/commands.tsv`.

## Run them

- Run in a clean container against the sandbox or a test account.
- Replace placeholders with test values. Never real keys.
- Skip commands that change production. Mark them "not run: production".

## Table

| File | Block | Command | Result | Fix |
|---|---|---|---|---|
| docs/install.md | 0 | `npm install example-sdk` | pass | |
| docs/auth.md | 2 | `example login --token $TOKEN` | fail: unknown flag | flag renamed to `--api-key` |

## Rules

- A command that fails is fixed in the docs or filed as a bug the same day.
- A command that cannot be run safely is labelled in the doc (for example "requires a production account").
- Keep the audit files. The next audit compares against them.
