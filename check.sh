#!/bin/bash
set -e
cd -- "$(dirname -- "$0")"
echo "=== Calculator quality gate ==="
python3 -m pytest -v test_calculator.py
echo "QUALITY GATE PASSED"
echo "=== Batch Calculator quality gate ==="
python3 -m pytest -v test_batch_calculator.py
echo "QUALITY GATE PASSED"
