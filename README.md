# dynamo/log-report — repaired Terminal-Bench 2 (Harbor) task

A repaired TB2 (Harbor) task. The agent parses an Apache-style access log at
`/app/access.log` and writes a small JSON summary to `/app/report.json` with three keys:
`total_requests`, `unique_ips`, and `top_path`.

## Layout

```
task.toml                 # manifest: artifacts array, [task], [metadata], [verifier], [agent], [environment]
instruction.md            # the prompt the agent sees (prompt-style, ends with the timeout line)
environment/
  Dockerfile              # single image, approved base pinned by @sha256, bakes pinned pytest deps
  access.log              # seed input
solution/
  solve.sh                # oracle entrypoint -> runs solve.py
  solve.py                # reference logic; writes /app/report.json
tests/
  test.sh                 # runs pytest, writes reward.txt + ctrf.json to /logs/verifier/
  test_outputs.py         # 4 tests, 1:1 with instruction success criteria (asserts real values)
```

## Run locally

```bash
harbor run -p . --agent oracle   # reference solution  -> reward 1.0
harbor run -p . --agent nop      # no-op agent         -> reward 0.0
```

## What was broken (and fixed)

- **task.toml** — `artifacts` was a string pointing at the wrong file (`/app/out.json`) →
  now a top-level array `["/app/report.json"]`.
- **environment/Dockerfile** — base was `python:latest` (unpinned) and it `COPY`ed a leaked
  reference solution (`solution_hint.py`) → now an approved base pinned by `@sha256` digest,
  no solution files, pinned `pytest`/`pytest-json-ctrf` baked in.
- **verifier** — only checked the file existed/was non-empty → now asserts the real values
  (`total_requests == 6`, `unique_ips == 3`, `top_path == "/index.html"`), one test per
  criterion; `test.sh` writes `reward.txt` + `ctrf.json` to `/logs/verifier/`.
- **instruction.md** — vague and inconsistent with the verifier → now names the absolute
  output path and exact JSON schema, lists 4 numbered success criteria that map 1:1 to the
  tests, and ends with the CI-enforced timeout line.

Four-way consistency: instruction path == `task.toml` artifacts == verifier assertions ==
what `solve.sh` writes — all `/app/report.json`.

## Calibration

- `harbor run --agent oracle` → reward **1.0** (4/4 tests pass)
- `harbor run --agent nop` → reward **0.0** (4/4 tests fail)
- Bugged solution (wrong `total_requests`) → reward **0.0** (`test_total_requests` fails)
