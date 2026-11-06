# Kitsune Evaluation — Aidan Yurick

**Course:** Rutgers ECE 424 — Information & Network Security  
**Project:** Training-Data Contamination in Kitsune Network Intrusion Detection  
**Contributor:** Aidan Yurick

## 1. Overview

This component evaluates how training-data contamination affects the detection performance of Kitsune's KitNET neural network.

The project compares models trained under four contamination conditions:

- 0% — Clean baseline
- 1% — Low contamination
- 5% — Moderate contamination
- 10% — High contamination

My responsibility is to analyze anomaly scores produced by these models and calculate detection-performance metrics.

## 2. Implemented Features

The Python evaluation script (`evaluate.py`) currently supports:

- ROC-AUC calculation
- True-positive rate (TPR)
- False-positive rate (FPR)
- False-negative rate (FNR)
- Confusion-matrix counts: TP, TN, FP, FN
- CSV input containing anomaly scores and ground-truth labels
- Validation of matching record indices
- Synthetic sanity testing
- Export of calculated metrics to `outputs/metrics.csv`

The current script evaluates one score file per execution. Automated comparisons across all four contamination conditions remain future integration work.

## 3. Requirements

- Python 3
- Visual Studio Code or another Python-compatible environment

The current evaluation script uses Python's standard library and does not require additional packages.

## 4. Running the Evaluation

Open a terminal inside the `evaluation` folder.

To execute the synthetic demonstration:

`python evaluate.py --demo`

To save a verification log:

`python evaluate.py --demo | Tee-Object -FilePath metrics_sanity.log`

For actual model-generated scores:

`python evaluate.py --labels path/to/labels.csv --scores path/to/scores.csv --threshold 0.5`

The threshold value shown is an example. The real experimental threshold must be selected using separate validation data before final test evaluation.

## 5. Input Data Format

The evaluation script expects two CSV files.

**Ground-truth labels:**

| row_index | label |
|---|---|
| 0 | 0 |
| 1 | 1 |

A label of 0 means benign traffic, while 1 means malicious traffic.

**Anomaly scores:**

| row_index | anomaly_score |
|---|---|
| 0 | 0.12 |
| 1 | 0.87 |

Both CSV files must refer to the same evaluation records.

## 6. Preliminary Sanity Check

The synthetic demonstration uses six labeled records with predefined anomaly scores and a threshold of 0.50.

Expected results:

| Metric | Result |
|---|---:|
| ROC-AUC | 0.8889 |
| TPR | 1.0000 |
| FPR | 0.3333 |
| FNR | 0.0000 |
| True positives | 3 |
| True negatives | 2 |
| False positives | 1 |
| False negatives | 0 |

**Result:** The synthetic sanity check passed during local execution.

Evidence is saved in `metrics_sanity.log` and `outputs/metrics.csv`.

These results verify the basic evaluation logic. They do not represent the detection performance of the actual KitNET model.

## 7. Remaining Work

- Obtain real KitNET anomaly scores from Breyson.
- Obtain matching ground-truth labels for the held-out evaluation set.
- Establish a fixed threshold using validation data.
- Evaluate each contamination condition.
- Compare ROC-AUC, TPR, FPR, and FNR across the conditions.
- Prepare experimental figures, Results, Discussion, and Conclusion.

## 8. Individual Contribution

I implemented and tested the evaluation component used to measure the effectiveness of Kitsune's intrusion detection.

My work provides the framework for determining whether training-data contamination changes the system's ability to distinguish benign and malicious traffic.

The current checkpoint demonstrates a working synthetic evaluation harness. Actual KitNET experimental analysis remains pending.
