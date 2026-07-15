#!/bin/bash
# Verifier entrypoint. Copied to /tests/test.sh and run after the agent phase
# (tests/ is NOT present in the environment during the agent's run).
#
# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile), so no network access is needed here.

# Run the grader. --ctrf emits a standard CTRF JSON report for logging.
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
status=$?

# Always (re)write the reward on every code path, so a reward file the agent
# may have created is never trusted.
if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
