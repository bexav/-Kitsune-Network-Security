
# KitNET Baseline Evidence

Contributor: Breyson Tacza

## Completed
- Installed Python 3.11.9 and compatible dependencies.
- Imported the original KitNET implementation.
- Executed a synthetic training smoke test.
- Confirmed the model reached anomaly-detection mode.
- Obtained anomaly score: 30.004454302317647.

## Reproduction
Run from the original KitNET-py repository root:

python baseline_smoketest.py

Dependencies:
- numpy==1.26.4
- pandas==2.2.3
- scipy
- matplotlib

Original KitNET implementation:
https://github.com/ymirsky/KitNET-py

## Evidence
- baseline_smoketest.py
- baseline_smoketest_script.log

## Limitations
This test uses synthetic feature vectors, not real network traffic.
Clean SYN DoS and ARP MITM experiments are still pending.
The script requires the original KitNET.py and its dependencies.
