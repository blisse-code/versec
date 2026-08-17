"""Representation-geometry helpers for comparing hidden-state trajectories
captured via VerseEvaluator.trace_hidden — projections, similarity, and
tangent-alignment metrics used to interpret battery results."""
import numpy as np


def project_parallel_perp(h: np.ndarray, S: np.ndarray):
    """Project vector h onto the subspace spanned by columns of S.

    Returns (h_parallel, h_perp).
    """
    if S.ndim == 1:
        S = S[:, None]
    Q, _ = np.linalg.qr(S)
    h_par = Q @ (Q.T @ h)
    h_perp = h - h_par
    return h_par, h_perp


def cka(X, Y):
    """Linear CKA (centered kernel alignment) between X (n x d1) and Y (n x d2)."""
    Xc = X - X.mean(0, keepdims=True)
    Yc = Y - Y.mean(0, keepdims=True)
    K = Xc @ Xc.T
    L = Yc @ Yc.T
    hsic = np.sum(K * L)
    norm = np.sqrt(np.sum(K * K) * np.sum(L * L)) + 1e-8
    return float(hsic / norm)


def rsa(X, Y):
    """Representational similarity: centered cosine on vectorized covariances."""
    def vec_cov(M):
        C = np.cov(M, rowvar=False)
        return C.flatten()
    a = vec_cov(X)
    b = vec_cov(Y)
    a = a - a.mean()
    b = b - b.mean()
    denom = (np.linalg.norm(a) * np.linalg.norm(b)) + 1e-8
    return float((a @ b) / denom)


def tangent_alignment(traj1: np.ndarray, traj2: np.ndarray):
    """Compare tangent directions along two trajectories (time x dim). Returns mean cosine."""
    d1 = np.diff(traj1, axis=0)
    d2 = np.diff(traj2, axis=0)
    num = 0.0
    den = 0.0
    for u, v in zip(d1, d2):
        nu = np.linalg.norm(u)
        nv = np.linalg.norm(v)
        if nu < 1e-9 or nv < 1e-9:
            continue
        num += (u @ v) / (nu * nv)
        den += 1
    return float(num / max(den, 1))
