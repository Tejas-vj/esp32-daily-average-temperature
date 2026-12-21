#!/bin/bash
# Runs the daily average temperature program.
cd "$(dirname "$0")/.." || exit 1

echo "Running ESP32 daily average temperature project..."
python3 src/main.py
status=$?

if [ $status -eq 0 ]; then
    echo "Done. See results/output and results/reports."
else
    echo "Program failed. See logs/execution.log"
fi
exit $status
