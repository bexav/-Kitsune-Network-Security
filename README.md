# Kitsune Network Security Project

Rutgers University | ECE 424 | Fall 2026
Paper ID / Team: N01

## Team Members

- Xavier Martinez
- Breyson Tacza
- Aidan Yurick

## Research Question

How does training-data contamination affect
KitNET's ability to detect anomalous network traffic?

## Threat Model

The attacker can influence traffic observed during
training but cannot directly modify model parameters,
source code, or detection thresholds.

All experiments use offline datasets.

## Final Replication Results

| Contamination | ROC-AUC | Benign Alerts | Post-Activation Alerts |
|---|---:|---:|---:|
| 0% | 0.9267 | 2.17% | 85.65% |
| 1% | 0.8917 | 2.12% | 42.54% |
| 5% | 0.9037 | 2.14% | 69.22% |
| 10% | 0.8969 | 2.02% | 65.57% |

All contaminated models showed reduced detection
performance. The relationship was not monotonic.

## Installation

Requires Python 3.11.9.

    git clone https://github.com/xnm2-a11y/-Kitsune-Network-Security.git
    cd -Kitsune-Network-Security
    git clone https://github.com/ymirsky/KitNET-py.git
    python -m pip install -r requirements.txt

Use the original Mirai feature dataset and the
KitNET version documented in the experiment protocol.

## Run Experiments

    python run_n01_profiles.py

## Experimental Evidence

Results are stored in outputs/verified_profiles/.

- Comparison metrics and graph
- Experimental protocol
- Held-out anomaly scores
- Validation scores
- Replacement indices
- Execution log: contamination_run.log

## Individual Contributions

| Member | Technical Contribution |
|---|---|
| Breyson Tacza | Baseline implementation and verification |
| Xavier Martinez | Contamination pipeline, Mirai baseline, and final replication experiments |
| Aidan Yurick | Evaluation, ROC analysis, original comparison, and interpretation |

## Limitations

- Single Mirai capture and replacement seed.
- Event-period labels rather than verified packet labels.
- Offline feature-level contamination.
- Final replication differs from earlier presentation results.

## Reference

Mirsky et al. Kitsune: An Ensemble of Autoencoders
for Online Network Intrusion Detection. NDSS 2018.

Original implementation:
https://github.com/ymirsky/KitNET-py

## Reproducibility

Verified experiment commit:
19d14f126f02703a5e4e5eaa73c812749173fdb8

### Exact Upstream Version

KitNET-py commit:
02eb5e804568ee9f3968d4fc5bdfd37a9c0bc190

Mirai dataset SHA-256:
be168322cef5a95791425b92600fc7d9882c2284cd9aae37d50e160622689362

Python: 3.11.9
Random seed: 7
Maximum autoencoder size: 10

Threshold: 95th percentile of each model's
benign validation scores.

