"""Numerical audit of quotient-metric stability under fixed frame changes."""
import numpy as np


def qmetric(M):
    return abs(np.linalg.det(M)) / np.linalg.norm(M, "fro")


def smin(M):
    return np.linalg.svd(M, compute_uv=False)[-1]


rng = np.random.default_rng(7)
for _ in range(50):
    U = rng.normal(size=(2, 2))
    V = rng.normal(size=(2, 2))
    if abs(np.linalg.det(U)) < 0.1 or abs(np.linalg.det(V)) < 0.1:
        continue
    M = rng.normal(size=(2, 2))
    if abs(np.linalg.det(M)) < 0.01:
        continue
    ratio = qmetric(U @ M @ V) / qmetric(M)
    upper = np.sqrt(2.0) * np.linalg.norm(U, 2) * np.linalg.norm(V, 2)
    lower = smin(U) * smin(V) / np.sqrt(2.0)
    assert ratio <= upper * (1 + 1e-10)
    assert ratio >= lower * (1 - 1e-10)

print("intrinsic quotient metric is stable under fixed left/right frames: passed")
