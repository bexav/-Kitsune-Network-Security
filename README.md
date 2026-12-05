# Kitsune Network Security Project

**Rutgers ECE 424 — Fall 2026**

**Project:** Training-Data Contamination in Kitsune Network Intrusion Detection

**Team:** Xavier Martinez, Breyson Tacza, Aidan Yurick

## Project Objective

We are investigating how malicious network traffic introduced during KitNET's training period affects its ability to detect future network attacks.

We plan to compare clean training against 1%, 5%, and 10% training-data contamination using ROC-AUC, TPR, FPR, and FNR.

All experiments use offline, approved datasets.

---

## 1. Breyson — Baseline Implementation

**Responsibility:** Get the original KitNET model working with clean training data and save the results for the group's experiments.

### Completed

- [x] Downloaded the original KitNET-py implementation and Mirai dataset.
- [x] Documented the original repository, dataset, and source-file SHA-256 hashes.
- [x] Created `baseline/run_baseline.py` to run KitNET on real network traffic features.
- [x] Trained the model using clean data without learning from the evaluation set.
- [x] Generated anomaly scores and saved them in `outputs/baseline_scores.csv`.
- [x] Verified that all expected periods were processed and all scores were finite.
- [x] Saved the execution log in `logs/baseline_sanity.log`.
- [x] Added the experiment settings and results to `outputs/baseline_manifest.json`.
- [x] Updated `baseline/README.md` with installation and execution instructions.

### Baseline Results

The original KitNET model ran successfully using 100,000 Mirai observations with 115 features.

| Metric | Result |
|---|---|
| Total observations | 100,000 |
| Features | 115 |
| Evaluation scores | 37,338 |
| Validation threshold | 0.03786448 |
| Event-period ROC-AUC | 0.93046 |
| Benign alert rate | 2.17% |
| Post-activation alert rate | 86.26% |
| Runtime | 50.98 seconds |

The model generally produced low anomaly scores during the benign period and higher scores after malware activation.

These results use event-period labels rather than verified packet-level attack labels. They show how the clean model performed, not how contamination affects detection.

### Files

- `baseline/run_baseline.py`
- `baseline/README.md`
- `baseline/requirements-baseline.txt`
- `outputs/baseline_scores.csv`
- `outputs/baseline_validation_scores.csv`
- `outputs/baseline_event_period_labels.csv`
- `outputs/baseline_manifest.json`
- `logs/baseline_sanity.log`

---

## 2. Aidan — Evaluation and Metrics

**Your responsibility:** Evaluate the performance of the baseline and contaminated models.

### Tasks

- [ ] Create `evaluate.py` to load anomaly scores and ground-truth labels from held-out evaluation data.
- [ ] Calculate ROC-AUC, TPR, FPR, and FNR.
- [ ] Establish the detection threshold using clean validation data, not the final evaluation set.
- [ ] Compare clean, 1%, 5%, and 10% contamination conditions.
- [ ] Generate a plot of ROC-AUC versus contamination percentage.
- [ ] Generate a comparison table for the final report.
- [ ] Verify metric calculations with a small dataset containing known expected results.
- [ ] Save evaluation logs and figures.

### Deliverables

- `evaluation/evaluate.py`
- `evaluation/README.md`
- `outputs/metrics.csv`
- `outputs/auc_comparison.png`
- `logs/metrics_sanity.log`

**Important:** All experiments must use the same held-out evaluation data, with identical labels and feature order. Do not tune the threshold on the final test data.

---

## 3. Xavier — Contamination Pipeline

**Responsibility:** Generate contaminated training datasets for the 5% and 10% experimental conditions.

### Completed

- [x] Implemented Python contamination logic.
- [x] Generated synthetic demonstration datasets.
- [x] Verified 5% and 10% sample replacement counts.
- [x] Created JSON manifests describing contamination.
- [x] Verified that the held-out evaluation file was unchanged.
- [x] Drafted Threat Model and Methods documentation.

### Remaining

- [ ] Integrate real Kitsune-compatible feature data from Breyson.
- [ ] Confirm the malicious sample counts and feature-column compatibility.
- [ ] Run the 5% and 10% contamination experiments using those features.
- [ ] Share the contaminated training datasets with Breyson and Aidan.

---

## 4. Integration and Final Checkpoint

Once all components are uploaded:

1. Breyson runs the clean baseline.
2. Xavier prepares the contaminated training files.
3. Breyson runs KitNET training on the contaminated files.
4. Aidan evaluates the clean and contaminated model outputs.
5. Everyone checks the experiment logs and reviews the report.

### Required Checkpoint Evidence

- [ ] Runnable code with instructions.
- [ ] At least one checkable sanity-check trace.
- [ ] Bounded-contribution plan.
- [ ] Evidence identifying each member's actual contributions.
- [ ] Updated experimental protocol and logs.
- [ ] Identified fallback trace.

**Current fallback candidate:** Xavier's `outputs/manifest_10pct.json`, accompanied by `sanity_test.log`. This demonstrates the synthetic contamination pipeline only, not the full KitNET baseline.

### Collaboration Rules

Before starting work, run `git pull`. Keep your component in its assigned directory, commit changes with descriptive messages, and run `git push` to share updates.

Each member should maintain their own execution logs and document which files and experiments they personally completed.

**Note:** Completed experimental results are not expected at this checkpoint. The priority is demonstrating a working, reproducible project with clear responsibilities.
