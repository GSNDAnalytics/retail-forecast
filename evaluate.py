"""Rolling one-month-ahead retail forecast evaluation."""
import csv
import sys
from statistics import mean
from datetime import date

def evaluate(values):
    if len(values) < 14:
        raise ValueError("Supply at least 14 consecutive monthly observations")
    for name in ("seasonal", "trend-adjusted"):
        errors = []
        for t in range(13, len(values)):
            prediction = values[t-12]
            if name == "trend-adjusted":
                prediction += mean(values[i] - values[i-12] for i in range(12,t))
            errors.append(abs(values[t] - prediction))
        print(f"{name}: MAE {mean(errors):.2f} across {len(errors)} months")

if __name__ == "__main__":
    with open(sys.argv[1]) as source:
        reader = csv.reader(source)
        next(reader)
        months, values = [], []
        for stamp, value in reader:
            day = date.fromisoformat(stamp)
            months.append(day.year * 12 + day.month)
            values.append(float(value))
        if any(b-a != 1 for a,b in zip(months,months[1:])):
            raise ValueError("Monthly input must be consecutive and ordered")
    evaluate(values)
