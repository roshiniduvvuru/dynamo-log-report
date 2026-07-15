# dynamo/log-report — fixed Terminal-Bench 2 (Harbor) task

A repaired Harbor task. The underlying task is simple: parse an Apache-style
access log (`/app/access.log`) into a small JSON summary at `/app/report.json`
with `total_requests`, `unique_ips`, and `top_path`. The repo fixes the broken
*authoring* so the task is reproducible and graded honestly.

## Run it

```bash
harbor run -p log-report -a oracle    # reference solution -> reward 1
harbor run -p log-report --agent nop  # no-op agent        -> reward 0
```

## What was broken, and the fix (four axes)

| Axis | Defect | Fix |
|------|--------|-----|
| **Format** | `artifacts = "/app/out.json"` — a **string** (schema needs an array) pointing at a file nothing produces | `artifacts = ["/app/report.json"]`, matching the real output |
| **Environment** | `FROM python:latest` (unpinned) **and** `COPY solution_hint.py` leaked the reference solution into the agent image | Base pinned by `@sha256` digest; `solution_hint.py` removed from the build context and deleted |
| **Verifier** | Only checked the file **exists / is non-empty** (gameable — `echo '{}'` passes); wrote reward to `/app/reward.txt`; no CTRF | Content checks (`total_requests==6`, `unique_ips==3`, `top_path=="/index.html"`); reward at `/logs/verifier/reward.txt`; CTRF at `/logs/verifier/ctrf.json` |
| **Instruction** | Vague prose, no output path/schema, no success criteria | Exact path + keys, 5 numbered success criteria that map 1:1 to the verifier tests |

## Evidence

- `oracle` → `reward.txt = 1`, CTRF `tests=5 passed=5 failed=0`
- `nop` → `reward.txt = 0`, CTRF `tests=5 passed=0 failed=5`
- Wrong solution (`total_requests: 5`) → `reward.txt = 0`, `assert 5 == 6` fails
  `test_criterion_3_total_requests`
