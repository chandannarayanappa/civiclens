from collections import defaultdict
from validation import integer, label, rows


def analyze(data):
    totals = defaultdict(lambda: [0, 0])
    for row in rows(data, "budget"):
        category = label(row, "category")
        totals[category][0] += integer(row, "planned_cents", high=10**14)
        totals[category][1] += integer(row, "actual_cents", high=10**14)
    report = []
    for category, (planned, actual) in sorted(totals.items()):
        variance = actual - planned
        report.append({"Category": category, "Planned cents": planned, "Actual cents": actual,
                       "Variance cents": variance,
                       "Variance percent": round(100 * variance / planned, 2) if planned else ""})
    return report
