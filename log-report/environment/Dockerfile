# Approved allowlisted base image, pinned by digest (python 3.13-slim-bookworm).
FROM public.ecr.aws/docker/library/python:3.13-slim-bookworm@sha256:01f42367a0a94ad4bc17111776fd66e3500c1d87c15bbd6055b7371d39c124fb

# Test dependencies, pinned and baked into the single image so the verifier
# installs nothing at verify time. No solution or tests are copied in.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

# Pre-create the parent dir of every output path the agent writes.
RUN mkdir -p /app

WORKDIR /app

# Seed input only. Lives in environment/data/ and is copied to the agent path.
COPY data/access.log /app/access.log
