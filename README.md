<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Developer Relations Lead Agent: The DevRel lead that runs every command in your docs before your users do. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Developer Relations Lead: docs that work when developers try them

AI developer relations agent: an AI agent skill for any AI assistant or agent.

<h3>The DevRel lead that runs every command in your docs before your users do.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/developer-relations-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a quickstart run in an empty container breaks at a renamed flag, then passes after one changed line." width="100%"></picture></p>

</div>

**Developer Relations Lead Agent** is a free, open-source AI agent skill. It runs the commands of your docs in a throwaway container and names the first one that breaks and why. It also keeps a test record behind every "tested" claim and prepares deprecation notices and community fact sheets. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Every command, with its file and line</h3>

<img align="right" src="assets/row-1.svg" alt="Every command, with its file and line: a captured run" width="470">

One run lists what your docs ask people to type. Blocks marked no-run are left out.

<br clear="all">

<h3>"Tested" means there is a record</h3>

<img align="right" src="assets/row-2.svg" alt='"Tested" means there is a record: quoted from the worked example' width="470">

A claim with no test behind it goes back to what the vendor's docs say.

<br clear="all">

<h3>How long until it works</h3>

<img align="right" src="assets/row-3.svg" alt="How long until it works: quoted from the worked example" width="470">

It times a new developer's first successful call and flags the quickstart when that gets worse.

<br clear="all">

<h3>Changes with fair warning</h3>

<img align="right" src="assets/row-4.svg" alt="Changes with fair warning: quoted from the worked example" width="470">

A removal goes out with a date and a migration snippet that was run once.

<br clear="all">

**What it won't do:** writing the full docs (use the [Technical Writer Agent](https://github.com/bhaweshtibrewal/technical-writer-agent)) or building the integration (use the [Integrations Engineer Agent](https://github.com/bhaweshtibrewal/integrations-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The agent works like a developer relations lead. It:

1. Compares what your docs claim with what has actually been run, using three labels: proven, documented and untested.
2. Ranks which tools and integrations to document next, by demand and effort.
3. Runs connection tests and writes a record for each, so every "proven" label is backed.
4. Runs your quickstart in a throwaway container with `run_docs.py`: pass, fail with the first error line, not run with the reason.
5. Lists every command in the docs with `doc_commands.py` (file and line, blocks carrying the no-run marker skipped) and has eight usual failures with their fix.
6. Turns repeat developer questions into docs fixes and checks listings after each release.
7. Prepares fact sheets for developer community posts, written by a person.
8. Tracks time to first successful call, steps to first success and the docs pages that end in a support question.
9. Writes deprecation notices with a migration snippet that was run once and a removal date.
10. **Connect your own AI page.** One page with every working door and a copy-ready line for each; planned doors stay
    on the roadmap.
11. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/developer-relations-lead-agent.md`, detects
    what it can and asks at most 5 questions with defaults (never a secret, never over your edits).

Test record, quickstart run, docs audit and fact sheet templates plus a worked example are in
`skills/developer-relations-lead-agent/references/`.

**A new user says "does not work for me". On your machine it works.** The commands of your README run in an empty container, in order,
as a stranger would type them. You see the first one that breaks and why:

```text
$ python3 scripts/run_docs.py scripts/sample-docs/quickstart.md --image node:22-alpine --copy scripts/sample-docs \
    --values scripts/sample-docs/values.txt --success "message sent" --no-network --yes
| 3 | quickstart.md:8 | `node cli.mjs login --token $POSTBOX_KEY` | FAIL: error: unknown option --token. Did you mean --api-key? |
| 4 | quickstart.md:14 | `node cli.mjs serve` | serves: port 8787, left running |
5 of 6 commands ran: 4 passed, 1 failed. 1 not run.
FIRST SUCCESS: command 5, after 3 seconds of machine time and 5 commands to copy.
```

Shortened, with an invented tool. Without `--yes` you only get the plan. Nothing of your disk is mounted, test values are never printed
and commands that publish or deploy are left out. With `--copy` the container has no network unless you add `--network`. It needs Docker and an image that is already on your machine. Run it inside
`skills/developer-relations-lead-agent/`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/developer-relations-lead-agent
cd developer-relations-lead-agent/examples
python3 ../skills/developer-relations-lead-agent/scripts/doc_commands.py docs/ --tsv
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/developer-relations-lead-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only developer-relations-lead-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/developer-relations-lead-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 3 short questions after the first result and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/developer-relations-lead-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus two standard-library Python scripts. The one that runs your docs needs Docker. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Never fix a command in your head. Run what the page says, letter by letter.
- "Tested" or "works today" appears only with a test record behind it. The record says what was run and what was not.
- Read out how many commands ran and how many did not. "4 of 6 ran" is not "the docs work".
- Commands that publish, push or deploy are not run. The script leaves them out. So do you.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Test whether our product works with this IDE or AI tool, and write it up."
- "Run our quickstarts end to end and tell me what breaks."
- "Check every command in the docs still works."
- "A developer asked this twice. Fix the docs."
- "Which integrations should we document next?"
- "Prepare a fact sheet for a Hacker News or Reddit post."

## Example prompts

```text
Test whether our API works from an AI coding agent using the MCP server in packages/mcp. Write a test record and a short guide.

Run the commands of my README in a clean container and tell me what a new developer would hit.

List every shell command in docs/ with file and line. Which of them still use the old flag?

We are renaming the --token flag. Write the deprecation notice and a migration snippet you ran once.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Developer Relations Lead Agent is one folder in the open Agent Skills format (`skills/developer-relations-lead-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/developer-relations-lead-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install developer-relations-lead-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/developer-relations-lead-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only developer-relations-lead-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/developer-relations-lead-agent
mkdir -p ~/.agents/skills && cp -R developer-relations-lead-agent/skills/developer-relations-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Developer Relations Lead Agent?

Developer Relations Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It runs the commands of your docs in a throwaway container and names the first one that breaks and why. It also keeps a test record behind every "tested" claim and prepares deprecation notices and community fact sheets.

### Does Developer Relations Lead Agent work with my AI assistant?

Yes. Developer Relations Lead Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Developer Relations Lead Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Developer Relations Lead Agent installed?

Run `npx skills add bhaweshtibrewal/developer-relations-lead-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Developer Relations Lead Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install developer-relations-lead-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/developer-relations-lead-agent
/plugin install developer-relations-lead-agent@developer-relations-lead-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/developer-relations-lead-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/developer-relations-lead-agent
cp -R developer-relations-lead-agent/skills/developer-relations-lead-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/developer-relations-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/developer-relations-lead-agent/SKILL.md          the workflow (Agent Skills format)
skills/developer-relations-lead-agent/references/   playbooks, templates and checklists the skill loads on demand
skills/developer-relations-lead-agent/references/connect-your-own-ai-page.md   reference
skills/developer-relations-lead-agent/scripts/          run_docs.py (runs the docs in a container, needs Docker) and doc_commands.py (lists them)
tests/                            python3 tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/developer-relations-lead-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/developer-relations-lead-agent/issues/new?template=agent-got-it-wrong.yml&agent=Developer%20Relations%20Lead%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/developer-relations-lead-agent/edit/main/skills/developer-relations-lead-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Developer Relations Lead Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
