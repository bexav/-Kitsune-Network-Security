import csv
import random
import json
import hashlib
from pathlib import Path

folder = Path("data")
output = Path("outputs")
folder.mkdir(exist_ok=True)
output.mkdir(exist_ok=True)

def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.reader(f))

def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Create DEMO data only if real inputs are not present.
benign_path = folder / "benign.csv"
attack_path = folder / "attack.csv"
eval_path = folder / "evaluation.csv"

if not benign_path.exists():
    write_csv(benign_path,
              [["feature1", "feature2"]] +
              [[i, i * 0.1] for i in range(100)])

if not attack_path.exists():
    write_csv(attack_path,
              [["feature1", "feature2"]] +
              [[1000 + i, 50 + i] for i in range(20)])

if not eval_path.exists():
    write_csv(eval_path,
              [["feature1", "feature2"], [50, 5]])

benign = read_csv(benign_path)
attacks = read_csv(attack_path)

assert benign[0] == attacks[0], "CSV columns differ"

header = benign[0]
clean_rows = benign[1:]
attack_rows = attacks[1:]

evaluation_before = file_hash(eval_path)

for percent in [5, 10]:
    rng = random.Random(7)
    count = len(clean_rows) * percent // 100

    assert count > 0
    assert len(attack_rows) >= count

    positions = rng.sample(range(len(clean_rows)), count)
    chosen = rng.sample(attack_rows, count)

    training = [row.copy() for row in clean_rows]

    for position, attack in zip(positions, chosen):
        training[position] = attack.copy()

    csv_path = output / f"training_{percent}pct.csv"
    log_path = output / f"manifest_{percent}pct.json"

    write_csv(csv_path, [header] + training)

    manifest = {
        "experiment": f"{percent}% contamination",
        "seed": 7,
        "total_training_rows": len(training),
        "malicious_rows": count,
        "actual_contamination_percent": 100 * count / len(training),
        "replaced_positions_zero_based": sorted(positions),
        "evaluation_sha256": evaluation_before,
        "input_type": "demo_or_user_supplied"
    }

    log_path.write_text(json.dumps(manifest, indent=2))

    assert len(training) == len(clean_rows)
    assert sum(training[p] in attack_rows for p in positions) == count

    print(f"{percent}%: {count} malicious / {len(training)} rows")

assert file_hash(eval_path) == evaluation_before
print("Sanity checks passed!")
print("Evaluation dataset unchanged.")