# Changelog

All notable changes to Developer Relations Lead Agent are listed here. Versions follow semantic versioning.

## v0.6.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.3

- The page has a new title: "Developer Relations Lead: docs that work when developers try them". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.2

- Fixed: the crew's hub refused v0.6.1, because three pages showed the no-run comment as a live HTML comment. They describe it in words now and name the place to copy it from: the top of `scripts/doc_commands.py`. The comment itself works as before.

## v0.6.1

- Fixed: `run_docs.py --copy` promised to leave secrets out, but `prod.env`, `.git-credentials`, `service-account.json`, `terraform.tfstate`, `secrets.yaml`, `.docker/config.json` and more went into a container that could reach the internet. Many more names are left out now. If you ran v0.6.0 with `--copy` on docs you did not write yourself, look at what the folder held and replace those keys.
- Changed: with `--copy` the container has no network, because no list of names is complete. A step that downloads something needs `--network` now.
- Fixed: the plan cut each command at 90 characters and hid all further lines. It shows every character now, and hidden ones are written out. It also says what the network reaches: the internet, your own network and with Docker Desktop also services on your machine.
- Fixed: a command that writes without end filled the disk. It is stopped at 20 MB.
- Fixed: a test value could be shown in part when the error line was cut in the middle of it. Codes that change your terminal are left out of the error line.

## v0.6.0

- New: `scripts/run_docs.py` runs the commands of your docs in a throwaway container, in order. Each one gets a
  result: pass, the first error line or the reason why it was not run. The time to the first success stands below. Shows a plan first and runs only with `--yes`. Needs Docker.
- Fixed: `doc_commands.py` listed the lines of a here-document or a loop as commands of their own. They are one command now.
- Fixed: `doc_commands.py` ended with "0 command(s)" as if all was fine when it had found nothing. It stops now and counts the blocks
  without a language tag that it did not read.
- Changed: `references/docs-command-audit.md` goes from the error line to the fix. `references/quickstart-run.md` is gone, the script
  does that work.
- `SKILL.md` is shorter and shows the plan before it asks anything.

## v0.5.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Added `references/agent-setup-file.md`: a setup file an AI agent can follow safely.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `developer-relations-lead-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
