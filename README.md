# dynamo/log-report

A Terminal-Bench 2 (Harbor) task. The agent is given an Apache-style access log at
`/app/access.log` and must write a JSON summary to `/app/report.json` with three
keys: `total_requests`, `unique_ips`, and `top_path`.

The task lives under [`log-report/`](log-report/) in canonical Harbor layout:

```
log-report/
├── task.toml                  # manifest (artifacts, metadata, timeouts, environment)
├── instruction.md             # the prompt the agent sees
├── solution/                  # oracle reference solution (never baked into the image)
│   ├── solve.sh
│   └── solve.py
├── environment/
│   ├── Dockerfile             # single image; approved base pinned by digest
│   └── data/access.log        # seed input, COPYed to /app/access.log
└── tests/                     # verifier (added only at verify time)
    ├── test.sh                # runs pytest, writes reward to /logs/verifier/
    └── test_outputs.py        # one test per instruction success criterion
```

## Run it

```bash
harbor run -p log-report -a oracle    # reference solution -> reward 1
harbor run -p log-report --agent nop  # no-op agent        -> reward 0
```

Locally verified: oracle scores reward 1.0 (CTRF 5/5 passed), nop scores reward 0.0,
and the agent image contains no solution or test files.
