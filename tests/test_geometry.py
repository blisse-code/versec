import numpy as np
import pytest

from verse_eval.geometry import project_parallel_perp, cka, rsa, tangent_alignment


def test_project_parallel_perp_decomposition():
    rng = np.random.default_rng(0)
    S = rng.normal(size=(5, 2))
    h = rng.normal(size=5)
    h_par, h_perp = project_parallel_perp(h, S)
    assert np.allclose(h_par + h_perp, h, atol=1e-8)
    # h_perp should be (near) orthogonal to the span of S
    Q, _ = np.linalg.qr(S)
    assert np.allclose(Q.T @ h_perp, 0, atol=1e-8)


def test_cka_self_similarity_is_one():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(20, 4))
    assert cka(X, X) == pytest.approx(1.0)


def test_rsa_self_similarity_is_one():
    rng = np.random.default_rng(2)
    X = rng.normal(size=(20, 4))
    assert rsa(X, X) == pytest.approx(1.0)


def test_tangent_alignment_identical_trajectories():
    rng = np.random.default_rng(3)
    traj = rng.normal(size=(10, 3)).cumsum(axis=0)
    assert tangent_alignment(traj, traj) == pytest.approx(1.0)


def test_tangent_alignment_bounded():
    rng = np.random.default_rng(4)
    traj1 = rng.normal(size=(10, 3))
    traj2 = rng.normal(size=(10, 3))
    score = tangent_alignment(traj1, traj2)
    assert -1.0 - 1e-6 <= score <= 1.0 + 1e-6
