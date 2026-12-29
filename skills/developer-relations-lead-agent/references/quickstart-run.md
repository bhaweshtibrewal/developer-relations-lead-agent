# Weekly quickstart run

## Set up a clean environment

```bash
docker run --rm -it -v "$PWD/run:/run" node:22 bash   # or python:3.12, or the stack the quickstart targets
```

Use a fresh test account or a sandbox reset each week.

## Run

1. Open the quickstart as a new developer would, from the public docs page.
2. Copy each command exactly as shown. Do not fix it in your head.
3. Record the output of every step in `run/<date>/step-<n>.txt`.
4. Time the run from the first step to the first successful call.
5. If a step fails, note the exact error, then try the obvious fix a developer would try and note that too.

## Report

```
QUICKSTART: <name>      DATE: <date>      ENVIRONMENT: <image, versions>
RESULT: pass | fail at step <n>
TIME TO FIRST CALL: <minutes>
| Step | Command | Expected | Got | Pass |
|---|---|---|---|---|
FAILURES: <exact error text>
FIX: <docs change or bug link>
```

## Target

Every quickstart passes end to end every week. A failure is fixed in the docs, or filed as a bug, the same day.
