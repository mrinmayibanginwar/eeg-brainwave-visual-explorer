"""Shared core: loading, ordering, retrieval, metrics."""
import numpy as np, pandas as pd

REPS = ["all", "fft", "non_fft"]
ARRANGEMENTS = ["original", "random", "similarity"]
meta = pd.read_csv("artifacts/metadata.csv")
Z = np.load("artifacts/z.npy")
cache = np.load("artifacts/embeddings.npz")

def order(arrangement, rep="all"):
    if arrangement == "original":
        return np.arange(len(meta))
    if arrangement == "random":
        return np.random.default_rng(42).permutation(len(meta))
    return cache[f"order_{rep}"]

def similar(i, rep="all", k=10):
    E = cache[f"emb_{rep}"]
    s = E @ E[i]                      # cosine similarity (rows are unit length)
    s[i] = -np.inf
    top = np.argsort(-s)[:k]
    return top, s[top]

def neighbour_agreement(rep, k=10):
    E, y = cache[f"emb_{rep}"], meta.label.to_numpy()
    S = E @ E.T
    np.fill_diagonal(S, -np.inf)
    hit = y[np.argsort(-S, axis=1)[:, :k]] == y[:, None]
    return pd.Series(hit.mean(1)).groupby(y).mean()

def adjacent_agreement(o):
    y = meta.label.to_numpy()[o]
    return float((y[1:] == y[:-1]).mean())
