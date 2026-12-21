import csv
import logging

logger = logging.getLogger("esp32")


def write_clean_records(records, path):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "temperature"])
        for stamp, temp in records:
            writer.writerow([stamp.strftime("%Y-%m-%d %H:%M:%S"), temp])
    logger.info("Clean records saved: %s", path)


def write_daily_csv(daily, path):
    fields = ["date", "average", "minimum", "maximum", "readings"]
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(daily)
    logger.info("Daily averages saved: %s", path)


def write_report(daily, valid_count, skipped, path):
    lines = [
        "DAILY AVERAGE TEMPERATURE REPORT",
        "=" * 44,
        "Valid readings : %d" % valid_count,
        "Skipped rows   : %d" % skipped,
        "Days processed : %d" % len(daily),
        "",
        "%-12s%8s%8s%8s%8s" % ("Date", "Avg", "Min", "Max", "Count"),
        "-" * 44,
    ]
    for d in daily:
        lines.append("%-12s%8.2f%8.1f%8.1f%8d" % (
            d["date"], d["average"], d["minimum"], d["maximum"], d["readings"]))
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    logger.info("Report saved: %s", path)
