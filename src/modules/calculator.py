import logging

logger = logging.getLogger("esp32")


def daily_average(records):
    """records: list of (datetime, temperature).
    Returns a list of dicts, one per day, sorted by date."""
    groups = {}
    for stamp, temp in records:
        groups.setdefault(stamp.date(), []).append(temp)

    result = []
    for day in sorted(groups):
        temps = groups[day]
        result.append({
            "date": day.isoformat(),
            "average": round(sum(temps) / len(temps), 2),
            "minimum": min(temps),
            "maximum": max(temps),
            "readings": len(temps),
        })
    logger.info("Calculated daily averages for %d day(s)", len(result))
    return result
