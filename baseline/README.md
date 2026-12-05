# N01 — Clean KitNET baseline (Breyson)

**Course:** Rutgers ECE 424, Fall 2026  
**Research:** Training-data contamination in Kitsune/KitNET intrusion detection

## Current evidence status

- **Verified in this shared repository:** `baseline_smoketest.py` and `baseline_smoketest_script.log` confirm the original KitNET library ran on *synthetic* 3-feature observations and produced the finite score `30.004454302317647`.
- **Reported separately in the team's presentation:** a 100,000-row, 115-feature clean Mirai baseline with a saved plot, real anomaly scores, and an execution log.
- **Not present in the supplied repository ZIP:** the original real-feature CSV or PCAP/feature extractor, `baseline_mirai.png`, `baseline_scores.csv`, `baseline_run_v2.log`, dataset/source checksums, and the original working `example.py`/compatibility edits. **Do not claim the real run has been reproduced from this ZIP yet.**
- **New reproducibility runner:** `run_baseline.py` implements the *documented* Mirai split and saves score/label CSVs and a run log. Its file handling was tested using a simulated KitNET interface. **It has NOT been validated on actual KitNET/Mirai data in this review.** Prefer your previously working example + actual outputs, if available; compare output values before replacing it.

## Original algorithm

The model comes from Yisroel Mirsky's original [KitNET-py](https://github.com/ymirsky/KitNET-py), not from this student repo. It requires at least `KitNET.py`, `corClust.py`, `dA.py`, and `utils.py` in the external original source folder. Use the recorded original Git commit and preserve attribution (MIT licensed). If your working baseline used the full [Kitsune-py](https://github.com/ymirsky/Kitsune-py) PCAP pipeline, preserve that code path as the **primary** reproduction and do not confuse PCAP input with already extracted numerical features.

## Requirements

- Python **3.11** (original work used Python 3.11.9)
- NumPy **1.26.4** and SciPy (original KitNET `corClust.py` needs SciPy)
- Original KitNET source code downloaded separately; **not bundled in this repository**
- Approved **pre-extracted numeric feature CSV** with 100,000 rows and 115 columns, in the original consistent feature order. A single header row is allowed. There must be no index column or label column.

From your environment:

```powershell
python -m pip install -r baseline/requirements-baseline.txt
```

## Running the Mirai clean baseline

From the **root** of the student repository, replace the two example paths with the paths on your PC:

```powershell
python baseline/run_baseline.py --features "C:\path\to\mirai_features.csv" --kitnet-dir "C:\path\to\KitNET-py"
```

The runner recreates a **new** model with max autoencoder size 10, FM grace period parameter 5000, and AD grace period parameter 50000, then processes each row in order without training on final evaluation rows. The original KitNET uses an inclusive grace-period counter: this yields the 5,001-row feature mapping stage and 50,000-row autoencoder training stage described in our slides.

Split of the 100,000 ordered rows (zero-based index; start inclusive, end exclusive):

| Stage | Start | End exclusive | Rows |
|---|---:|---:|---:|
| Feature mapping | 0 | 5,001 | 5,001 |
| Autoencoder training | 5,001 | 55,001 | 50,000 |
| Clean threshold validation | 55,001 | 60,000 | 4,999 |
| Benign evaluation | 60,000 | 70,000 | 10,000 |
| Excluded transition | 70,000 | 72,662 | 2,662 |
| Post-activation evaluation | 72,662 | 100,000 | 27,338 |

The runner writes:

- `outputs/baseline_scores.csv` — `row_index,anomaly_score`, **37,338 evaluation observations**, with original zero-based row indices; this is compatible with Aidan's `evaluation/evaluate.py`.
- `outputs/baseline_event_period_labels.csv` — `row_index,label`, with `0` for the benign evaluation period and `1` for the post-activation period. **These are EVENT-PERIOD PROXY LABELS, not packet-level ground truth.**
- `outputs/baseline_validation_scores.csv` — the **4,999 separate clean validation scores** used for threshold selection.
- `outputs/baseline_manifest.json` — source checksum, configurations, split metadata, and threshold.
- `logs/baseline_sanity.log` — run trace, status and finite-score validation.

Threshold = **95th percentile** of separate clean validation scores, not calculated from held-out evaluation examples. The runner **does not claim** to produce packet-level detection metrics.

## Handoff to Aidan and Xavier

1. Save the actual verified score CSV and its **matching labels** for Aidan. `evaluate.py` expects both files to have identical `row_index` values; do not change row ordering.
2. Record the fixed threshold from `baseline_manifest.json`. From the `evaluation` folder, Aidan can run (substitute the actual threshold):

   ```powershell
   python evaluate.py --labels ../outputs/baseline_event_period_labels.csv --scores ../outputs/baseline_scores.csv --threshold ACTUAL_THRESHOLD
   ```

3. Supply the clean pre-extracted training features (or the precise feature extraction pipeline and dataset identity) to Xavier. Every contaminated run must reuse the same feature order, clean validation/evaluation rows, split, and model settings. Model weights and feature mapping must be reset for each condition.
4. Keep synthetic smoke test outputs clearly separate from *real* KitNET results. Do not use the demo `data/benign.csv`, `data/attack.csv` or `data/evaluation.csv` to claim real network detection performance.

## Final real-run verification checklist

- [ ] Locate original working `example.py` / full source and record the original commit and compatibility changes.
- [ ] Locate real Mirai dataset or feature CSV and record its SHA-256 checksum and data source.
- [ ] Reconcile prior saved `baseline_mirai.png`, `baseline_scores.csv`, and `baseline_run_v2.log` with the exact run script, threshold, and feature order.
- [ ] Run or otherwise independently reproduce the baseline with the actual original KitNET and the real Mirai feature data.
- [ ] Verify the exact row counts, saved score CSV, all finite anomaly scores, threshold, and selected baseline statistics.
- [ ] Commit only checked, attributed, appropriately sized result files and logs to GitHub. If the dataset is too large or restricted to redistribute, archive it where allowed and record its source and hash instead of committing it.
- [ ] Inform Xavier and Aidan of the location and schema of the verified baseline outputs.
