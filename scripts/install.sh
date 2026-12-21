#!/bin/bash
# Checks the tools needed by the project and prepares the folders.
cd "$(dirname "$0")/.." || exit 1

echo "Checking Python 3..."
if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 not found. Installing..."
    sudo apt update && sudo apt install python3 -y
fi
python3 --version

mkdir -p data/input data/processed results/output results/reports logs
echo "Setup complete."
