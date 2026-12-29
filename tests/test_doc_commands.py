"""Tests for doc_commands.py. No network."""
import importlib.util
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/developer-relations-lead-agent/scripts/doc_commands.py"
spec = importlib.util.spec_from_file_location("doc_commands", P)
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)

DOC = """# Quickstart

```bash
# install
npm install example-sdk
$ example login
```

<!-- no-run -->

```sh
example delete-everything
```

```console
$ example --version
example 1.2.3
```

```bash
example deploy \\
  --region one
```

```
untagged command
```
"""


def test_extracts_commands_with_line_numbers():
    got = dc.commands_in(DOC)
    assert (5, "npm install example-sdk") in got and (6, "example login") in got


def test_no_run_block_is_skipped():
    assert all("delete-everything" not in cmd for _, cmd in dc.commands_in(DOC))


def test_console_output_lines_are_not_commands():
    cmds = [cmd for _, cmd in dc.commands_in(DOC)]
    assert "example --version" in cmds and "example 1.2.3" not in cmds


def test_line_continuations_are_joined():
    cmds = [cmd for _, cmd in dc.commands_in(DOC)]
    assert "example deploy --region one" in cmds


def test_untagged_only_on_request():
    assert "untagged command" not in [c for _, c in dc.commands_in(DOC)]
    assert "untagged command" in [c for _, c in dc.commands_in(DOC, include_untagged=True)]


def test_folder_walk_and_table():
    with tempfile.TemporaryDirectory() as d:
        pathlib.Path(d, "a.md").write_text(DOC)
        pathlib.Path(d, "b.txt").write_text("```bash\nignored\n```\n")
        rows = dc.collect([d])
        assert len(rows) == 4 and all(r[0].endswith("a.md") for r in rows)
        table = dc.render(rows)
        assert table.count("\n| ") == 4 and "4 command(s)" in table
        assert dc.main([str(pathlib.Path(d, "missing"))]) == 2


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_scripts_run_with_no_crew_folder():
    import os
    import subprocess
    import sys as _sys
    scripts = sorted((pathlib.Path(__file__).resolve().parents[1] / "skills").glob("*/scripts/*.py"))
    assert scripts
    def body(tmp):
        for s in scripts:
            r = subprocess.run([_sys.executable, "-I", str(s), "--help"], capture_output=True, text=True, cwd=tmp,
                               timeout=60)
            assert r.returncode == 0, (s.name, r.stderr)
        assert not os.path.exists(".crew")
    _in_empty_dir(body)
