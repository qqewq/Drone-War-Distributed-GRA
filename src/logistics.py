"""
Distributed logistics module: JIT routing, inventory balancing, foam reporting.
Модуль распределённой логистики: JIT-маршрутизация, балансировка запасов, отчётность по пене.
"""

import math
import random
from typing import Dict, List, Tuple

class LogisticsNode:
    def __init__(self, node_id: str, initial_inventory: Dict[str, int]):
        self.id = node_id
        self.inventory = initial_inventory.copy()
        self.foam = 0.0
        self.neighbors = []  # list of (neighbor_id, pheromone, foam_penalty)

    def update_local_foam(self, supply_delay: float, assembly_error_rate: float):
        """
        Compute Φ_local = 0.6*delay + 0.4*error_rate (example weights)
        """
        self.foam = 0.6 * supply_delay + 0.4 * assembly_error_rate

    def request_components(self, component: str, quantity: int) -> List[Tuple[str, int]]:
        """
        Returns list of (neighbor_id, amount) to request.
        Uses ant colony probability with foam penalty.
        """
        if component in self.inventory and self.inventory[component] >= quantity:
            return []  # fulfill locally
        needed = quantity - self.inventory.get(component, 0)

        # Build probabilities
        probs = []
        for nb, pheromone, foam_penalty in self.neighbors:
            # P_ij = (tau_ij)^beta * (1/Φ_ij)^gamma
            tau = pheromone
            inv_phi = 1.0 / (foam_penalty + 1e-6)
            beta, gamma = 1.2, 0.8
            weight = (tau ** beta) * (inv_phi ** gamma)
            probs.append(weight)
        total = sum(probs)
        if total == 0:
            return []
        probs = [p/total for p in probs]

        # Choose neighbor via roulette
        chosen_idx = random.choices(range(len(self.neighbors)), weights=probs, k=1)[0]
        chosen_id = self.neighbors[chosen_idx][0]
        return [(chosen_id, needed)]

    def balance_inventory(self, target_level: int):
        """
        Simple balancing: if any component stock > target_level, push to neighbors.
        """
        for comp, qty in list(self.inventory.items()):
            if qty > target_level and self.neighbors:
                surplus = qty - target_level
                per_neighbor = surplus // len(self.neighbors)
                for nb, _, _ in self.neighbors:
                    # In real system, send to nb; here just decrement local
                    self.inventory[comp] -= per_neighbor


class LogisticsCoordinator:
    """L₁ level coordinator that aggregates foam from all nodes and reports to L₃."""

    def __init__(self):
        self.nodes: Dict[str, LogisticsNode] = {}

    def register_node(self, node: LogisticsNode):
        self.nodes[node.id] = node

    def aggregate_foam(self) -> float:
        """Φ_log = average(Φ(node))"""
        if not self.nodes:
            return 0.0
        return sum(n.foam for n in self.nodes.values()) / len(self.nodes)

    def run_optimization_cycle(self):
        """Perform JIT routing and balancing across all nodes."""
        for node in self.nodes.values():
            node.balance_inventory(target_level=10)  # example target
        # update pheromones (simplified: decay + reinforcement)
        for node in self.nodes.values():
            for i, (nb, tau, phi) in enumerate(node.neighbors):
                new_tau = tau * 0.9 + 1.0 / (phi + 1e-6)
                node.neighbors[i] = (nb, new_tau, phi)
