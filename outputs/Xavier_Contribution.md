Xavier Martinez — Individual Contribution

Technical Component: Training-Data Contamination Pipeline

I put together a Python pipeline to simulate training data contamination in Kitsune's KitNET IDS. It takes the benign and malicious traffic feature CSV files and then replaces a set percentage of the benign training data with malicious data.

Threat Model

The attacker can inject malicious traffic during the KitNET learning phase but cannot directly alter the detector's code, model parameters or detection threshold. We simulate this threat in our experiments using offline datasets.

Experimental Methods

I've implemented two of the assigned contamination conditions (5% and 10%) with a fixed random seed of 7 for reproducibility. The script creates separate contaminated training datasets and associated JSON manifests which record the experimental parameters and the positions of the rows that were replaced.

Sanity Check and Results

Check: contamination counts, size of training set and integrity of evaluation file.

On synthetic demonstration data with 100 training samples the pipeline replaced 5 samples for the 5% condition and 10 samples for the 10% condition. Both sanity checks passed and the eval file was unchanged.

Remaining Work

Integrate the pipeline with the original Kitsune feature datasets and Breyson's baseline implementation. Aidan will be looking at detection performance in terms of AUC, TPR, FPR and FNR.

The synthetic demo doesn't in any way establish the real effect of contamination on detection performance.

