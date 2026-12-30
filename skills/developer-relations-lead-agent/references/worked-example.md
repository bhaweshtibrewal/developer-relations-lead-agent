# Worked example (invented)

A developer tool company with 18 people ships an API, a CLI and two SDKs. One week of developer relations work.
Every number below is invented.

## Monday: command audit

`python3 S/doc_commands.py docs/ README.md > audit/week-19/commands.md` lists 86 commands in 23 files. Run in a clean
container with a test account: 82 pass, 3 fail, 1 not run (production).

| # | File:line | Command | Result | Fix |
|---|---|---|---|---|
| 14 | docs/cli/auth.md:22 | `example login --token $TOKEN` | fail: flag renamed to `--api-key` | docs fix PR |
| 51 | docs/sdk/python.md:9 | `pip install example` | fail: package is `example-sdk` | docs fix PR |
| 77 | docs/admin/reset.md:4 | `example reset --all` | not run: production | marked no-run |

## Tuesday: quickstart run

Time to first successful call: 11 minutes (last month 8). Steps: 9. Over a quarter worse, so the quickstart is this
week's first fix: the run stalled at step 3, on the renamed flag.

## Wednesday: proof labels

The docs say three AI assistants are "tested". Records exist for two. The third becomes "documented" with the vendor
page and date until a connection test is run and recorded.

## Thursday: deprecation

The `--region` flag goes away in 60 days. Notice, migration snippet (run once) and date go to the Technical Writer
Agent. The changelog line is ready for the release.

## Friday: measures

Top docs pages that ended in a support question: auth (6), rate limits (4), webhooks (3). Auth gets a rewrite brief.
