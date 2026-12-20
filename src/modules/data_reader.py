import csv
import glob
import logging
import os
from datetime import datetime

logger = logging.getLogger("esp32")


def read_records(input_dir, timestamp_format, min_temp, max_temp):
    """Read every CSV file in input_dir. Each row must be: timestamp,temperature.
    Returns (valid_records, skipped_count)."""
    records = []
    skipped = 0
    files = sorted(glob.glob(os.path.join(input_dir, "*.csv")))

    if not files:
        logger.warning("No CSV files found in %s", input_dir)

    for path in files:
        logger.info("Reading file: %s", path)
        with open(path, newline="") as f:
            for row in csv.reader(f):
                if len(row) < 2:
                    skipped += 1
                    continue
                if row[0].strip().lower().startswith("time"):
                    continue  # header row
                try:
                    stamp = datetime.strptime(row[0].strip(), timestamp_format)
                    temp = float(row[1].strip())
                except ValueError:
                    logger.warning("Bad row skipped: %s", row)
                    skipped += 1
                    continue
                if temp < min_temp or temp > max_temp:
                    logger.warning("Out-of-range value skipped: %s", row)
                    skipped += 1
                    continue
                records.append((stamp, temp))

    logger.info("Valid records: %d, skipped: %d", len(records), skipped)
    return records, skipped
