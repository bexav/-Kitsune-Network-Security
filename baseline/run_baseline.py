"""Reproduce N01's clean, event-period Mirai baseline using original KitNET.

This script requires PRE-EXTRACTED numeric feature vectors. It does not read
PCAPs or download datasets. It intentionally does not treat event periods as
verified per-packet attack labels.

Original implementation: https://github.com/ymirsky/KitNET-py
"""

from __future__ import annotations

import argparse
import csv
from contextlib import redirect_stdout
import hashlib
import importlib
import json
import math
from pathlib import Path
import sys
import time
from typing import Iterator

import numpy as np


# Half-open [start, end) row ranges, zero-based. Matches N01 presentation.
PERIODS = [
    ("feature_mapping", 0, 5_001),
    ("autoencoder_training", 5_001, 55_001),
    ("threshold_validation", 55_001, 60_000),
    ("benign_evaluation", 60_000, 70_000),
    ("excluded_transition", 70_000, 72_662),
    ("post_activation_evaluation", 72_662, 100_000),
]
REQUIRED_ROWS = 100_000
TRAIN_END = 55_001


def numeric_rows(filename: Path, expected_features: int) -> Iterator[np.ndarray]:
    """Yield numeric rows from a headerless CSV or CSV with one header row."""
    with filename.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        first_record = True
        for physical_line, fields in enumerate(reader, 1):
            if not fields or all(not field.strip() for field in fields):
                continue
            try:
                numbers = np.array([float(value) for value in fields], dtype=np.float64)
            except ValueError as exc:
                if first_record:
                    print(f"Skipping CSV header on line {physical_line}")
                    first_record = False
                    continue
                raise ValueError(f"Non-numeric feature value on CSV line {physical_line}") from exc
            first_record = False
            if numbers.shape != (expected_features,):
                raise ValueError(
                    f"Line {physical_line} has {len(numbers)} features; "
                    f"expected {expected_features}. Check feature order and input file."
                )
            if not np.isfinite(numbers).all():
                raise ValueError(f"Missing or non-finite feature on line {physical_line}")
            yield numbers


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_csv(path: Path, columns: list[str], rows: list[tuple]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, message):
        for stream in self.streams:
            stream.write(message)
        return len(message)

    def flush(self):
        for stream in self.streams:
            stream.flush()


def run(args: argparse.Namespace) -> None:
    if not args.features.is_file():
        raise FileNotFoundError(f"Feature CSV not found: {args.features}")
    if not (args.kitnet_dir / "KitNET.py").is_file():
        raise FileNotFoundError(
            f"Missing KitNET.py in {args.kitnet_dir}. "
            "Download the ORIGINAL KitNET-py source; see baseline/README.md."
        )
    sys.path.insert(0, str(args.kitnet_dir.resolve()))
    KitNET = importlib.import_module("KitNET")

    print("N01 clean Mirai baseline (pre-extracted numerical features)")
    print("Features:", args.features.resolve())
    print("Feature SHA-256:", sha256(args.features))
    print("KitNET source directory:", args.kitnet_dir.resolve())
    print("KitNET configuration: maxAE=10, FMgrace=5000, ADgrace=50000")
    print("Model: NEW instance, clean training. No test-set learning.")
    print("WARNING: labels below identify event periods, NOT verified attack packets.")

    model = KitNET.KitNET(args.expected_features, 10, 5000, 50000)
    validation = []
    evaluated = []
    labels = []
    counters = {name: 0 for name, _start, _stop in PERIODS}
    start = time.perf_counter()
    rows_processed = 0
    for index, vector in enumerate(numeric_rows(args.features, args.expected_features)):
        if index >= REQUIRED_ROWS:
            raise ValueError("Input contains more than 100,000 rows; wrong dataset/split")
        score = float(model.process(vector))
        if not math.isfinite(score):
            raise ValueError(f"Non-finite anomaly score at row {index}")
        if index < TRAIN_END:
            phase = "feature_mapping" if index < 5_001 else "autoencoder_training"
        elif index < 60_000:
            phase = "threshold_validation"
            validation.append((index, score))
        elif index < 70_000:
            phase = "benign_evaluation"
            evaluated.append((index, score))
            labels.append((index, 0))
        elif index < 72_662:
            phase = "excluded_transition"
        else:
            phase = "post_activation_evaluation"
            evaluated.append((index, score))
            labels.append((index, 1))
        counters[phase] += 1
        rows_processed += 1
        if rows_processed % 20_000 == 0:
            print(f"Processed {rows_processed:,} feature rows")

    if rows_processed != REQUIRED_ROWS:
        raise ValueError(f"Only {rows_processed:,} rows; expected exactly 100,000")
    for name, start_idx, end_idx in PERIODS:
        if counters[name] != end_idx - start_idx:
            raise AssertionError(f"Unexpected count for {name}: {counters[name]}")
    if len(validation) != 4_999 or len(evaluated) != 37_338:
        raise AssertionError("Wrong validation/evaluation row counts")

    threshold = float(np.percentile([score for _, score in validation], 95))
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "baseline_validation_scores.csv", ["row_index", "anomaly_score"], validation)
    write_csv(out / "baseline_scores.csv", ["row_index", "anomaly_score"], evaluated)
    write_csv(out / "baseline_event_period_labels.csv", ["row_index", "label"], labels)
    duration = time.perf_counter() - start
    manifest = {
        "scope": "clean_mirai_event_period_baseline",
        "feature_csv": args.features.name,
        "feature_sha256": sha256(args.features),
        "kitnet_source_directory": args.kitnet_dir.resolve().name,
        "kitnet_source_repository": "https://github.com/ymirsky/KitNET-py",
        "kitnet_commit": None,  # Unverified; do not invent a Git commit ID.
        "kitnet_source_file_sha256": {
            name: sha256(args.kitnet_dir / name)
            for name in ("KitNET.py", "dA.py", "corClust.py", "utils.py")
        },
        "features": args.expected_features,
        "total_rows": rows_processed,
        "maximum_autoencoder_size": 10,
        "FM_grace_period_parameter": 5000,
        "AD_grace_period_parameter": 50000,
        "periods_zero_based_half_open": [
            {"name": name, "start": start_idx, "end": end_idx}
            for name, start_idx, end_idx in PERIODS
        ],
        "threshold_method": "95th percentile of separate benign validation period",
        "threshold": threshold,
        "validation_rows": len(validation),
        "evaluation_rows": len(evaluated),
        "evaluation_labels": "Event-period proxy (NOT packet-level ground truth)",
        "elapsed_seconds": duration,
    }
    (out / "baseline_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print(f"Processed {rows_processed:,} rows; evaluation {len(evaluated):,} rows")
    print(f"Validation 95th-percentile threshold: {threshold:.10g}")
    print("Wrote:", out / "baseline_scores.csv")
    print("Wrote:", out / "baseline_event_period_labels.csv")
    print("Wrote:", out / "baseline_validation_scores.csv")
    print("Wrote:", out / "baseline_manifest.json")
    print(f"Processing duration: {duration:.2f} seconds")
    print("PASS: all expected periods present; all scores finite")


def main() -> int:
    repo = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--features", type=Path, required=True, help="100,000-row numeric Mirai feature CSV")
    parser.add_argument("--kitnet-dir", type=Path, required=True, help="Folder containing original KitNET.py, dA.py, corClust.py")
    parser.add_argument("--expected-features", type=int, default=115)
    parser.add_argument("--output-dir", type=Path, default=repo / "outputs")
    parser.add_argument("--log", type=Path, default=repo / "logs" / "baseline_sanity.log")
    args = parser.parse_args()
    args.log.parent.mkdir(parents=True, exist_ok=True)
    with args.log.open("w", encoding="utf-8") as logfile:
        with redirect_stdout(Tee(sys.stdout, logfile)):
            try:
                run(args)
                return 0
            except Exception as exc:
                print(f"FAIL: {type(exc).__name__}: {exc}")
                return 1


if __name__ == "__main__":
    raise SystemExit(main())
