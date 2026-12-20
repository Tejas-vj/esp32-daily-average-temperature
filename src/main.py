import configparser
import logging
import os
import sys

from modules.data_reader import read_records
from modules.calculator import daily_average
from modules.report_writer import write_clean_records, write_daily_csv, write_report

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def path_from(config, key):
    return os.path.join(BASE_DIR, config.get("paths", key))


def setup_logging(log_file):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.FileHandler(log_file), logging.StreamHandler()],
    )
    return logging.getLogger("esp32")


def main():
    config = configparser.ConfigParser(interpolation=None)
    config.read(os.path.join(BASE_DIR, "config", "settings.conf"))

    logger = setup_logging(path_from(config, "log_file"))
    logger.info("Program started")

    for key in ("processed_dir", "output_dir", "report_dir"):
        os.makedirs(path_from(config, key), exist_ok=True)

    records, skipped = read_records(
        path_from(config, "input_dir"),
        config.get("settings", "timestamp_format"),
        config.getfloat("settings", "min_valid_temp"),
        config.getfloat("settings", "max_valid_temp"),
    )

    if not records:
        logger.error("No valid records found. Put ESP32 CSV files in data/input/")
        return 1

    write_clean_records(records, os.path.join(path_from(config, "processed_dir"), "clean_records.csv"))
    daily = daily_average(records)
    write_daily_csv(daily, os.path.join(path_from(config, "output_dir"), "daily_average.csv"))
    write_report(daily, len(records), skipped,
                 os.path.join(path_from(config, "report_dir"), "summary_report.txt"))

    print("\nDate        Average")
    for d in daily:
        print("%s  %.2f C" % (d["date"], d["average"]))

    logger.info("Program finished successfully")
    return 0


if __name__ == "__main__":
    sys.exit(main())
