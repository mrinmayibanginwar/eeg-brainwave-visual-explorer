"""Three representations -> PCA(50) -> L2 norm; cache embeddings and orders."""
import numpy as np, pandas as pd
from sklearn.decomposition import PCA

Z = np.load("artifacts/z.npy")
names = pd.read_csv("artifacts/pixel_map.csv")["feature"]
fft = names.str.startswith("fft_").to_numpy()

def chain(E):
    """Greedy nearest-neighbour path, starting at the item farthest from the mean."""
    S = E @ E.T
    order = [int(np.argmin(E @ E.mean(0)))]
    free = np.ones(len(E), bool); free[order[0]] = False
    while free.any():
        j = int(np.argmax(np.where(free, S[order[-1]], -np.inf)))
        order.append(j); free[j] = False
    return np.array(order)

cache = {}
for rep, mask in {"all": np.ones(len(names), bool), "fft": fft, "non_fft": ~fft}.items():
    E = PCA(50, random_state=42).fit_transform(Z[:, mask])
    E /= np.linalg.norm(E, axis=1, keepdims=True) + 1e-9
    cache[f"emb_{rep}"], cache[f"order_{rep}"] = E.astype("float32"), chain(E)
    print("done", rep)
np.savez_compressed("artifacts/embeddings.npz", **cache)
