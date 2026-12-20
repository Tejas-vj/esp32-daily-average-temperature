import csv
import math
import os
import random
from datetime import datetime, timedelta

random.seed(42)
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(base, "data", "input", "esp32_sample.csv")
os.makedirs(os.path.dirname(out), exist_ok=True)

start = datetime(2026, 12, 15, 0, 0, 0)
with open(out, "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["timestamp", "temperature"])
    for i in range(3 * 24 * 2):  # 3 days, one reading every 30 minutes
        t = start + timedelta(minutes=30 * i)
        hour = t.hour + t.minute / 60
        temp = 25 + 6 * math.sin((hour - 9) / 24 * 2 * math.pi) + random.uniform(-0.5, 0.5)
        writer.writerow([t.strftime("%Y-%m-%d %H:%M:%S"), round(temp, 1)])

print("Sample data written to", out)
