# KitNET Baseline — ECE 424

## Overview

For my part of our Kitsune project, I worked on getting the original KitNET model running with real network traffic data.

The goal was to create a clean baseline that our group could use to compare against experiments where the training data is contaminated.

I used the original [KitNET-py repository](https://github.com/ymirsky/KitNET-py) and its Mirai dataset (`mirai3.csv`).

## What I did

I downloaded the original KitNET implementation, set up the Python environment, and ran the model using the Mirai dataset.

The dataset has 100,000 rows and 115 features. I used a new KitNET model so that the evaluation data would not be included in training.

The experiment used these settings:

| Setting | Value |
|---|---|
| Total observations | 100,000 |
| Features | 115 |
| Maximum autoencoder size | 10 |
| Feature mapping | 5,001 rows |
| Autoencoder training | 50,000 rows |
| Threshold validation | 4,999 rows |
| Benign evaluation | 10,000 rows |
| Excluded transition | 2,662 rows |
| Post-activation evaluation | 27,338 rows |

## Results

The experiment ran successfully and generated 37,338 evaluation scores.

Here are the main results:

| Metric | Result |
|---|---|
| Validation threshold | 0.03786448 |
| Event-period ROC-AUC | 0.93046 |
| Benign alert rate | 2.17% |
| Post-activation alert rate | 86.26% |
| Runtime | 50.98 seconds |

The model generally gave lower anomaly scores during the benign period and higher scores after malware activation.

One important limitation is that the labels are based on the time periods in the dataset. They are not verified labels for individual attack packets. These results also do not show how contamination affects KitNET yet. They are just the clean baseline.

## How to run it

I used Python 3.11 with NumPy 1.26.4 and SciPy 1.14.1.

First, download the original [KitNET-py code](https://github.com/ymirsky/KitNET-py) and extract its `dataset.zip` file.

Make sure `KitNET.py`, `dataset/mirai3.csv`, and the `baseline` folder are in the same main directory.

Open PowerShell in that directory and install the dependencies:

```powershell
py -3.11 -m pip install -r .\baseline\requirements-baseline.txt
```

Then run:

```powershell
py -3.11 .\baseline\run_baseline.py --features .\dataset\mirai3.csv --kitnet-dir .
```

If everything runs correctly, the script will create the results in the `outputs` folder and save a log in `logs/baseline_sanity.log`.

## Output files

- `baseline_scores.csv` — anomaly scores from the evaluation periods.
- `baseline_event_period_labels.csv` — corresponding period labels.
- `baseline_validation_scores.csv` — scores used to calculate the threshold.
- `baseline_manifest.json` — dataset information, model settings, file hashes, and experiment details.
- `baseline_sanity.log` — log showing how the experiment ran.

The original KitNET source code and dataset are downloaded separately. The manifest records the dataset hash and source-file hashes used for my run.

## How this connects to the group project

My part provides the clean KitNET baseline.

Aidan can use the saved scores and labels for evaluation, while Xavier can use the same experiment settings and dataset split for the contamination experiments.

The baseline is complete and ran successfully. Comparing it against contaminated training runs is separate from this part of the project.
