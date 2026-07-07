#!/bin/bash
set -uo pipefail

# pytest is baked into the environment image (environment/Dockerfile).
pytest /tests/test_outputs.py -rA
status=$?

mkdir -p /logs/verifier
if [ $status -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
  echo 1 > /app/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
  echo 0 > /app/reward.txt
fi
