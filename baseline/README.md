
# KitNET Baseline Evidence

Contributor: Breyson Tacza

## Completed
- Set up Python 3.11.9.
- Installed compatible Python dependencies.
- Successfully imported the original KitNET model.
- Ran a synthetic training smoke test.
- Confirmed the model reached execute mode.
- Generated anomaly score: 30.004454302317647.

## Files
- baseline_smoketest.py: Reproducible test script.
- baseline_smoketest_script.log: Actual execution log.

## How to Run
1. Download https://github.com/ymirsky/KitNET-py
2. Place baseline_smoketest.py in the same folder as KitNET.py.
3. Install NumPy 1.26.4 and the required dependencies.
4. Run: python baseline_smoketest.py

## Limitations
The test uses synthetic data, not real network traffic.
Clean SYN DoS and ARP MITM baseline experiments
have not yet been completed.

## Next Steps
- Obtain compatible network-traffic features.
- Run clean training and evaluation experiments.
- Export anomaly scores for Aidan's evaluation.
- Compare clean and contaminated training.


### Preliminary Baseline Progress

- [x] Installed Python 3.11.9.
- [x] Created a Python virtual environment.
- [x] Installed compatible NumPy and pandas versions.
- [x] Successfully imported the original KitNET implementation.
- [x] Executed a synthetic KitNET training smoke test.
- [x] Confirmed KitNET reached execute mode.
- [x] Generated a finite anomaly score: 30.004454302317647.
- [x] Uploaded the test script and execution log to GitHub.

### Evidence

- baseline/baseline_smoketest.py
- baseline/baseline_smoketest_script.log

### Limitations

The current test uses synthetic feature vectors.
The clean SYN DoS and ARP MITM baseline experiments
have not yet been completed.
