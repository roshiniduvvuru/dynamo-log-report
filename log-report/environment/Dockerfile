# Base image pinned by digest for reproducibility (python:3.12-slim-bookworm).
FROM python@sha256:d50fb7611f86d04a3b0471b46d7557818d88983fc3136726336b2a4c657aa30b

# Test dependencies used by the verifier (tests/test.sh). These are test
# tooling only — no reference solution is present in the agent environment.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is copied into the agent environment.
COPY access.log /app/access.log
