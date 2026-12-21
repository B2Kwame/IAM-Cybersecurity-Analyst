"""Compare fictional access records with a small, approved role catalogue."""
import csv
from pathlib import Path

roles = {"Developer": {"chat", "repo"}, "Analyst": {"chat", "reports"}}


def review(row):
    if row["status"] not in {"active", "departed"} or row["role"] not in roles or row["enabled"] not in {"yes", "no"}:
        return "check input"
    active = row["status"] == "active"
    expected = roles[row["role"]] if active else set()
    actual = set(filter(None, row["permissions"].split("|")))
    issues = []
    if active != (row["enabled"] == "yes"):
        issues.append("account should be " + ("enabled" if active else "disabled"))
    for label, difference in [("extra", actual - expected), ("missing", expected - actual)]:
        if difference:
            issues.append(label + " " + ", ".join(sorted(difference)))
    return " / ".join(issues) or "matches"


if __name__ == "__main__":
    with Path(__file__).with_name("sample.csv").open(encoding="utf-8", newline="") as data:
        for record in csv.DictReader(data):
            print(record["worker"], review(record), sep=" - ")
