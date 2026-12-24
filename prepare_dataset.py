"""Clean the CSV, assign stable IDs, build one 49x52 'fingerprint' per row."""
from pathlib import Path
import numpy as np, pandas as pd

OUT = Path("artifacts"); OUT.mkdir(exist_ok=True)
df = pd.read_csv("data/emotions.csv")
df.columns = [c.replace("# ", "").strip() for c in df.columns]
X = df.drop(columns="label")
# Keep each feature family (mean, fft, covmat ...) together in the image
cols = sorted(X.columns, key=lambda c: c.split("_")[0])
X = X[cols].to_numpy(float)
Z = np.clip((X - X.mean(0)) / (X.std(0) + 1e-9), -3, 3).astype("float32")

pd.DataFrame({"id": [f"EEG{i:04d}" for i in range(len(df))], "row": range(len(df)),
              "label": df["label"]}).to_csv(OUT / "metadata.csv", index=False)
np.save(OUT / "z.npy", Z)                                  # 2548 = 49 x 52
pd.Series(cols, name="feature").to_csv(OUT / "pixel_map.csv", index_label="pixel")
print("Prepared", Z.shape)
