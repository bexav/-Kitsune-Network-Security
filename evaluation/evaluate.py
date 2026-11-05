import argparse
import csv
import math
from pathlib import Path


def read_labels(filename):
    with open(filename, newline="") as f:
        rows = list(csv.DictReader(f))

    result = {}
    for r in rows:
        i = int(r["row_index"])
        y = int(r["label"])
        if i in result or y not in (0, 1):
            raise ValueError("Duplicate row or invalid label")
        result[i] = y
    return result


def read_scores(filename):
    with open(filename, newline="") as f:
        rows = list(csv.DictReader(f))

    result = {}
    for r in rows:
        i = int(r["row_index"])
        s = float(r["anomaly_score"])
        if i in result or not math.isfinite(s):
            raise ValueError("Duplicate row or invalid score")
        result[i] = s
    return result


def evaluate(labels, scores, threshold):
    if set(labels) != set(scores):
        raise ValueError("Labels and scores must match")

    pairs = [(labels[i], scores[i]) for i in sorted(labels)]

    positive = [s for y, s in pairs if y == 1]
    negative = [s for y, s in pairs if y == 0]

    if not positive or not negative:
        raise ValueError("Both classes are required")

    auc = sum(
        (p > n) + 0.5 * (p == n)
        for p in positive
        for n in negative
    ) / (len(positive) * len(negative))

    tp = sum(y == 1 and s >= threshold for y, s in pairs)
    fp = sum(y == 0 and s >= threshold for y, s in pairs)
    fn = len(positive) - tp
    tn = len(negative) - fp

    return {
        "roc_auc": auc,
        "tpr": tp / len(positive),
        "fpr": fp / len(negative),
        "fnr": fn / len(positive),
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--labels")
    parser.add_argument("--scores")
    parser.add_argument("--threshold", type=float)
    args = parser.parse_args()

    if args.demo:
        labels = dict(enumerate([0, 0, 0, 1, 1, 1]))
        scores = dict(enumerate(
            [0.10, 0.20, 0.80, 0.70, 0.90, 0.95]
        ))
        threshold = 0.5
    else:
        if not args.labels or not args.scores or args.threshold is None:
            parser.error(
                "Provide --demo or --labels, --scores and --threshold"
            )
        labels = read_labels(args.labels)
        scores = read_scores(args.scores)
        threshold = args.threshold

    results = evaluate(labels, scores, threshold)

    for key, value in results.items():
        print(f"{key}: {value:.4f}" if isinstance(value, float)
              else f"{key}: {value}")

    if args.demo:
        assert abs(results["roc_auc"] - 8 / 9) < 1e-9
        assert (results["tp"], results["tn"],
                results["fp"], results["fn"]) == (3, 2, 1, 0)
        print("SANITY CHECK PASSED (synthetic data)")

    Path("outputs").mkdir(exist_ok=True)

    with open("outputs/metrics.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["threshold"] + list(results)
        )
        writer.writeheader()
        writer.writerow({"threshold": threshold, **results})

    print("Saved outputs/metrics.csv")


if __name__ == "__main__":
    main()