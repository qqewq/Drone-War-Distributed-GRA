"""
GRA Core Module - Foam calculation, hierarchical stability, nullification operators
Модуль ядра GRA - вычисление пены, иерархическая стабильность, операторы обнуления
"""

import numpy as np
from typing import List, Dict, Tuple, Callable

class FoamCalculator:
    """Calculates local and hierarchical foam Φ"""

    def __init__(self, weights: Dict[str, float]):
        """
        Args:
            weights: dictionary mapping metric names to alpha coefficients
                     словарь имён метрик → веса α
        """
        self.weights = weights

    def local_foam(self, metrics: Dict[str, float]) -> float:
        """
        Compute Φ at a single node.
        Вычисление Φ в одном узле.

        Φ = Σ α_k * σ_k
        """
        return sum(self.weights[k] * metrics[k] for k in self.weights if k in metrics)

    def hierarchical_gradient(self, foam_at_levels: List[float]) -> Tuple[float, float]:
        """
        Compute first and second derivative of foam with respect to hierarchy level.
        Вычисление первой и второй производной пены по уровню иерархии.

        Returns: (dΦ/dh, d²Φ/dh²)
        """
        h = np.arange(len(foam_at_levels))
        d1 = np.gradient(foam_at_levels, h)
        d2 = np.gradient(d1, h)
        return float(d1[-1]), float(d2[-1])  # return derivatives at top level

    def is_stable(self, foam_at_levels: List[float], tol: float = 1e-6) -> bool:
        """
        Check hierarchical stability condition:
        dΦ/dh ≈ 0 and d²Φ/dh² > 0
        """
        d1, d2 = self.hierarchical_gradient(foam_at_levels)
        return abs(d1) < tol and d2 > 0


class NullificationOperator:
    """
    Implements N(·) operator from ALL-IN-BIT: reduces state to optimal rank N.
    Реализует оператор N(·) из ALL-IN-BIT: приведение состояния к оптимальному рангу N.
    """

    def __init__(self, epsilon: float = 0.01):
        self.epsilon = epsilon

    def optimal_rank(self, state_matrix: np.ndarray) -> int:
        """
        Find minimal N such that projection error < epsilon.
        Находит минимальное N, при котором ошибка проекции < epsilon.
        """
        U, s, Vt = np.linalg.svd(state_matrix, full_matrices=False)
        cumulative_energy = np.cumsum(s**2) / np.sum(s**2)
        N = np.searchsorted(cumulative_energy, 1 - self.epsilon) + 1
        return int(N)

    def nullify(self, state: np.ndarray) -> np.ndarray:
        """
        Project state onto its optimal rank N subspace.
        Проецирует состояние на подпространство оптимального ранга N.
        """
        N = self.optimal_rank(state)
        U, s, Vt = np.linalg.svd(state, full_matrices=False)
        s_reduced = np.zeros_like(s)
        s_reduced[:N] = s[:N]
        return U @ np.diag(s_reduced) @ Vt


def swarm_subject_index(internal_foam: float, model_distance: float, max_distance: float, T: float = 1.0) -> float:
    """
    Compute S_i = exp(-internal_foam/T) * (1 - model_distance / max_distance)
    Вычисляет индекс субъектности S_i.
    """
    if max_distance == 0:
        return np.exp(-internal_foam / T)
    return np.exp(-internal_foam / T) * (1 - model_distance / max_distance)


def leader_selection(subjectivities: List[float]) -> int:
    """Return index of agent with highest S_i. Возвращает индекс агента с наибольшим S_i."""
    return int(np.argmax(subjectivities))
