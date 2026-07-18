#!/bin/bash

# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile).
mkdir -p /logs

pytest /tests/test_outputs.py -rA --ctrf /logs/ctrf.json
status=$?

if [ $status -eq 0 ]; then
  echo 1 > /logs/reward.txt
else
  echo 0 > /logs/reward.txt
fi

exit 0
