# Linux-Based Python Project for Calculating Daily Average Temperature from ESP32 Records

## About
Reads temperature records logged by an ESP32 (CSV: timestamp,temperature),
removes invalid readings, and calculates the daily average, minimum and maximum.
Results are saved as a CSV file and a text report. Every run is logged.

## Project structure
    src/        Python code (main.py and modules/)
    scripts/    install.sh, run.sh, sample data generator
    config/     settings.conf
    data/       input/ (raw ESP32 files), processed/ (cleaned data)
    results/    output/ (daily_average.csv), reports/ (summary_report.txt)
    logs/       execution.log
    tests/      unit tests
    docs/       documentation and project web page

## How to run
    bash scripts/install.sh
    python3 scripts/generate_sample_data.py   (only for test data)
    bash scripts/run.sh

## How to test
    python3 -m unittest discover -s tests

## Team 12
Tejas Javali (01FE26BEC019)
Pratham Sogali (01FE26BEC041)
Sudheer Alabal (01FE26BEC021)
Prajwal Kolambi (01FE26BEC142)
