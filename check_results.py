"""Audit a proposed row exclusion and replay public summaries with only Python 3.10+."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "results"
UTIL = "RevolvingUtilizationOfUnsecuredLines"
TARGET = "SeriousDlqin2yrs"
LABELS = ("<=1", "(1,10]", "(10,1000]", ">1000")


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def aggregate(rows):
    counts = {k: {"rows": 0, "positives": 0} for k in LABELS}
    for row in rows:
        ratio = float(row[UTIL])
        target = int(row[TARGET])
        require(math.isfinite(ratio) and ratio >= 0 and target in (0, 1), "Invalid ratio or target")
        label = LABELS[sum(ratio > x for x in (1, 10, 1000))]
        counts[label]["rows"] += 1
        counts[label]["positives"] += target
    return counts


def describe(groups, ref):
    require(set(groups) == set(LABELS), "Unexpected bands")
    for row in groups.values():
        require(all(type(row[k]) is int for k in ("rows", "positives")) and
                0 <= row["positives"] <= row["rows"], "Impossible label count")
    n = sum(g["rows"] for g in groups.values())
    k = sum(g["positives"] for g in groups.values())
    require((n, k) == (ref["raw_shape"][0], ref["target_positive_count"]), "Total mismatch")
    for i, cutoff in enumerate(["1", "10", "1000"], 1):
        total = sum(groups[label]["rows"] for label in LABELS[i:])
        require(total == ref["utilization"]["thresholds"][cutoff]["count"], "Band mismatch")
    kept = groups[LABELS[0]]
    return (1 - kept["rows"]/n, 1 - kept["positives"]/k, kept["positives"]/kept["rows"])


def digits():
    with (DATA / "digits-confusion-matrix.csv").open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        require(next(reader) == list(map(str, range(10))), "Class order changed")
        matrix = [list(map(int, row)) for row in reader]
    require(len(matrix) == 10 and all(len(r) == 10 and min(r) >= 0 for r in matrix), "Bad matrix")
    summary = read("digits.json")
    hits = sum(r[i] for i, r in enumerate(matrix))
    n = sum(map(sum, matrix))
    require((n, hits) == (summary["test_samples"], summary["correct"]), "Digit totals changed")
    mistakes = [sum(r)-r[i] for i, r in enumerate(matrix)]
    for i, r in enumerate(matrix):
        require(math.isclose(r[i]/sum(r), summary["classification_report"][str(i)]["recall"]),
                f"Recall mismatch for {i}")
    worst = mistakes.index(max(mistakes))
    print(f"Digits: {hits}/{n} correct. Class {worst} accounts for {mistakes[worst]}/{n-hits} errors.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="Optional original cs-training.csv, read only")
    args = parser.parse_args()
    ref = read("credit-risk.json")
    groups = read("utilization-bands.json")
    if args.data:
        require(hashlib.sha256(args.data.read_bytes()).hexdigest() == ref["input_sha256"],
                "Unexpected input file, check the dataset version")
        with args.data.open(encoding="utf-8-sig", newline="") as f:
            require(aggregate(csv.DictReader(f)) == groups, "Raw counts differ from published bands")
        print("Source hash and four observed bands match.")
    removed, lost, rate = describe(groups, ref)
    print(f"Excluding ratios >1 removes {removed:.3%} of rows and {lost:.2%} of positives.")
    print(f"Rate: {ref['target_positive_rate']:.3%} -> {rate:.3%}")
    digits()


if __name__ == "__main__":
    main()
