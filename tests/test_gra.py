"""
Unit tests for GRA core functions.
Модульные тесты для функций ядра GRA.
"""

import pytest
import numpy as np
from src.gra_core import FoamCalculator, NullificationOperator, swarm_subject_index, leader_selection

def test_local_foam():
    calc = FoamCalculator(weights={"delay": 0.5, "error": 0.5})
    metrics = {"delay": 2.0, "error": 0.1}
    assert calc.local_foam(metrics) == 0.5*2.0 + 0.5*0.1

def test_hierarchical_gradient():
    calc = FoamCalculator({})
    foam_levels = [0.5, 0.3, 0.2, 0.2]  # decreasing foam
    d1, d2 = calc.hierarchical_gradient(foam_levels)
    # gradient should be negative (foam decreasing), but we check magnitude
    assert d1 < 0
    # second derivative small
    assert abs(d2) < 0.5

def test_stability():
    calc = FoamCalculator({})
    # Perfectly stable: flat then positive curvature
    foam_levels = [0.2, 0.2, 0.2, 0.25]  # d1≈0, d2>0
    assert calc.is_stable(foam_levels, tol=0.05) is True
    foam_levels2 = [0.5, 0.4, 0.3, 0.2]  # d1 negative
    assert calc.is_stable(foam_levels2) is False

def test_nullification_operator():
    null = NullificationOperator(epsilon=0.1)
    # Create a low-rank matrix (3x3, rank 1)
    mat = np.outer([1,2,3], [4,5,6])
    N = null.optimal_rank(mat)
    assert N == 1
    reconstructed = null.nullify(mat)
    # Reconstruction should be close to original
    assert np.allclose(mat, reconstructed, atol=1e-5)

def test_swarm_subject_index():
    s = swarm_subject_index(internal_foam=0.1, model_distance=2.0, max_distance=10.0, T=1.0)
    expected = np.exp(-0.1) * (1 - 2.0/10.0)
    assert abs(s - expected) < 1e-6

def test_leader_selection():
    subjects = [0.1, 0.8, 0.3]
    assert leader_selection(subjects) == 1
