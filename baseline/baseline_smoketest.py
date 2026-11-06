
import numpy as np
import KitNET

# Small synthetic test of the original KitNET model
model = KitNET.KitNET(3, 2, 5, 10)

# Process 25 synthetic observations
for i in range(25):
    sample = np.array([
        float(i % 3),
        float(i % 5),
        float(i % 7)
    ])
    model.process(sample)

# Check that the model produces an anomaly score
score = model.process(np.array([50., 50., 50.]))

print("Test anomaly score:", score)
