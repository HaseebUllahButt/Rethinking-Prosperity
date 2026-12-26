#!/usr/bin/env bash
# Rebuild every table, result and figure from the raw files, then compare with the published ones.
# Run it from a fresh copy of the project, with the raw files in data/raw (see README.md).
set -euo pipefail
cd "$(dirname "$0")"
py=${PYTHON:-.venv/bin/python}

(cd data/raw && sha256sum --check --quiet ../RAW_FILES.sha256)
echo "Raw files match."
"$py" pipeline/build.py > /dev/null
"$py" pipeline/analyse.py > /dev/null &
one=$!
"$py" pipeline/causes.py > /dev/null &
two=$!
"$py" pipeline/people.py > /dev/null &
three=$!
wait $one && wait $two && wait $three
"$py" -m pytest -q pipeline
"$py" pipeline/compare.py
