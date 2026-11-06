# Kitsune Evaluation — Experimental Protocol

**Contributor:** Aidan Yurick  
**Project:** Training-Data Contamination in Kitsune Network Intrusion Detection

## 1. Research Objective

Determine whether introducing malicious traffic into KitNET's training data reduces its ability to detect subsequent malicious network activity.

## 2. Experimental Conditions

The group plans to compare four contamination levels:

| Condition | Contamination |
|---|---:|
| Clean baseline | 0% |
| Low contamination | 1% |
| Moderate contamination | 5% |
| High contamination | 10% |

Each condition requires a separately initialized and trained KitNET model.

## 3. Controlled Variables

For a fair comparison, experiments should maintain:

- The same held-out evaluation dataset
- Identical ground-truth labels
- Consistent feature ordering
- Consistent model configuration
- Documented random seeds
- A consistent threshold-selection procedure

The primary independent variable is the percentage of malicious records introduced during model training.

## 4. Evaluation Metrics

**ROC-AUC:** Measures how well anomaly scores distinguish malicious from benign traffic across thresholds.

**True-positive rate (TPR):** Fraction of malicious examples correctly detected.

TPR = TP / (TP + FN)

**False-positive rate (FPR):** Fraction of benign examples incorrectly flagged.

FPR = FP / (FP + TN)

**False-negative rate (FNR):** Fraction of malicious examples missed.

FNR = FN / (FN + TP)

The evaluation should report confusion-matrix counts alongside these metrics.

## 5. Evaluation Procedure

1. Obtain the clean baseline anomaly scores and matching test labels.
2. Select an appropriate detection threshold using validation data, not final test labels.
3. Evaluate the clean model using the held-out test set.
4. Repeat the evaluation for the contaminated model conditions.
5. Record all calculated metrics, model configurations, and relevant random seeds.
6. Compare the contaminated conditions against the clean baseline.
7. Investigate whether performance changes are consistent across conditions and attack types.

The existing script calculates metrics for one model output at a time. Combining the condition-level results into a consolidated comparison is planned.

## 6. Preliminary Execution Log

**Sanity check:** Synthetic ROC-AUC and confusion-matrix verification.

**Command:** `python evaluate.py --demo`

**Expected ROC-AUC:** 0.8889

**Expected confusion matrix:** TP=3, TN=2, FP=1, FN=0

**Observed status:** Passed in the local demonstration.

**Log:** `metrics_sanity.log`

**Output:** `outputs/metrics.csv`

The demonstration verifies the evaluator and does not establish the impact of poisoning on actual KitNET performance.

## 7. Planned Results and Discussion

Once real model outputs are available, the analysis will address:

- Whether ROC-AUC decreases as contamination increases.
- Whether malicious traffic becomes more difficult to detect.
- Whether false-positive or false-negative rates change.
- Whether different attack types respond differently to contamination.
- Limitations of the experimental dataset and training procedure.

Results will be interpreted based on observed evidence rather than assuming that contamination necessarily reduces accuracy.

## 8. Limitations and Remaining Dependencies

The current evaluation uses synthetic anomaly scores.

Real experimentation depends on Breyson supplying KitNET-generated anomaly scores and Xavier supplying controlled contaminated training data.

The current script does not automatically select thresholds, calculate confidence intervals, or aggregate all contamination conditions into one report.

These are planned extensions or integration tasks.

## 9. Checkpoint Evidence and Fallback

The evaluation component's fallback evidence is `metrics_sanity.log`, supported by `outputs/metrics.csv`.

This trace verifies the evaluation calculations on synthetic data.

The group should separately identify its official checkpoint fallback trace and ensure that the teaching staff can reproduce or inspect it.