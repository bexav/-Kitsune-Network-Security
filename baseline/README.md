# N01 — Clean KitNET baseline (Breyson)

**Course:** Rutgers ECE 424, Fall 2026  
**Project:** Training-data contamination in Kitsune/KitNET  
**Scope:** Clean baseline on original Mirai pre-extracted numeric features. Not a contaminated run or packet-level attack classification.

## Status as of December 5, 2026

**Completed and verified:** The original KitNET model processed 100,000 ordered Mirai feature rows (115 features per row), with a fresh model and no evaluation-row training. The actual saved CSVs, manifest, and run log were inspected for consistent row indices, finite scores, and a validation-derived threshold. The local execution log ended with `PASS: all expected periods present; all scores finite`.

| Evidence | Result |
| --- | ---: |
| Feature rows | 100,000 |
| Features | 115 |
| Feature-mapping phase | 5,001 rows |
| Autoencoder-training phase | 50,000 rows |
| Threshold-validation phase | 4,999 rows |
| Held-out benign evaluation | 10,000 rows |
| Excluded transition interval | 2,662 rows |
| Post-activation evaluation | 27,338 rows |
| Combined evaluation score rows | 37,338 |
| 95th-percentile validation threshold | 0.037864475547233774 |
| Local run duration | 50.98 seconds |

For context, an *event-period proxy* ROC-AUC computed from the supplied scores and period labels was **0.93046**, with 2.17% of held-out benign evaluation rows and 86.26% of post-activation evaluation rows exceeding the threshold. The `1` labels mean *observations from the post-activation period*, **not verified per-packet malware ground truth**. The baseline alone does not establish the impact of training-data contamination.

## Files to share

- `baseline/run_baseline.py`: reproducible clean-baseline runner, using the original KitNET model.
- `baseline/requirements-baseline.txt`: Python dependencies.
- `outputs/baseline_scores.csv`: 37,338 rows, `row_index,anomaly_score`.
- `outputs/baseline_event_period_labels.csv`: exactly matching 37,338 rows, `row_index,label`.
- `outputs/baseline_validation_scores.csv`: 4,999 held-out validation rows.
- `outputs/baseline_manifest.json`: parameters, data SHA-256, source-file SHA-256, split and threshold.
- `logs/baseline_sanity.log`: successful run trace; published copy redacts local Windows directory paths without changing run results.
- Existing synthetic `baseline/baseline_smoketest.py` and its log remain separate from real Mirai evidence.

## Reproduce locally

The external original code is from **[ymirsky/KitNET-py](https://github.com/ymirsky/KitNET-py)**. It is not copied into the student repository. Download the original source ZIP and extract `dataset.zip` to get `dataset/mirai3.csv`, or use a dataset with the **same SHA-256** documented in the manifest. Keep feature order intact. A changed dataset or changed KitNET source may produce different results.

Use **Python 3.11**. From a folder containing `baseline/` and with the original KitNET source and extracted dataset accessible:

```powershell
py -3.11 -m pip install -r .\baseline\requirements-baseline.txt
py -3.11 .\baseline\run_baseline.py --features .\dataset\mirai3.csv --kitnet-dir .
```

The command above is for the local layout where `baseline/`, `dataset/`, and `KitNET.py` are together in the original KitNET-py folder. For a cloned student repository, pass explicit paths to the downloaded original source and its dataset:

```powershell
py -3.11 .\baseline\run_baseline.py --features "C:\path\to\KitNET-py\dataset\mirai3.csv" --kitnet-dir "C:\path\to\KitNET-py"
```

The runner creates new `outputs/` score/label/manifest files and `logs/baseline_sanity.log` relative to its surrounding project directory (unless paths are overridden). The shared `baseline_manifest.json` was normalized for publication to avoid storing a private Windows path. The source commit ID was not verified, so `kitnet_commit` is deliberately `null`; the **actual four source-file SHA-256 fingerprints** are recorded instead. Rerunning the experiment will replace the output files and update runtime metadata.

## Exact data and source identification

- Dataset: `dataset/mirai3.csv` (100,000 rows × 115 numeric features)
- Dataset SHA-256: `be168322cef5a95791425b92600fc7d9882c2284cd9aae37d50e160622689362`
- Source origin: <https://github.com/ymirsky/KitNET-py>
- Source files: see `outputs/baseline_manifest.json` for individual file hashes; Git commit ID unknown.
- Dataset is **not included** in the student repository. Preserve its source and SHA-256; do not upload proprietary or restricted captures.

## Handoff to Aidan and Xavier

The baseline evaluation score CSV and event-period label CSV use identical original zero-based `row_index` values; retain row ordering. Aidan's `evaluation/evaluate.py` can load the shared output files with the validated threshold `0.037864475547233774`.

Xavier's contamination study requires additional independent experimental runs using the same feature order, clean validation/evaluation splits, and freshly initialized models. **No trained contamination comparison is claimed by this baseline submission.**
