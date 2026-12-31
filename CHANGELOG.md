# Changelog

All notable changes to Developer Relations Lead Agent are listed here. Versions follow semantic versioning.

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
