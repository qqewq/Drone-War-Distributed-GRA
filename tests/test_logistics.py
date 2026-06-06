"""
Unit tests for logistics module.
Модульные тесты для логистического модуля.
"""

import pytest
from src.logistics import LogisticsNode, LogisticsCoordinator

def test_local_foam_update():
    node = LogisticsNode("A", {"propeller": 10, "battery": 5})
    node.update_local_foam(supply_delay=0.5, assembly_error_rate=0.02)
    assert node.foam == 0.6*0.5 + 0.4*0.02

def test_component_request():
    node = LogisticsNode("A", {"propeller": 10})
    node.neighbors = [("B", 1.0, 0.1), ("C", 0.5, 0.2)]
    # Request 15 propellers, need 5
    req = node.request_components("propeller", 15)
    # Should return one neighbor request (due to stochastic, we just check format)
    assert len(req) == 1
    assert isinstance(req[0][0], str)
    assert req[0][1] == 5

def test_balance_inventory():
    node = LogisticsNode("A", {"motor": 50})
    node.neighbors = [("B", 1.0, 0.1), ("C", 1.0, 0.1)]
    node.balance_inventory(target_level=10)
    # After balancing, motor quantity should be reduced to target (surplus distributed)
    assert node.inventory["motor"] == 10

def test_coordinator_aggregation():
    coord = LogisticsCoordinator()
    node1 = LogisticsNode("1", {})
    node1.foam = 0.3
    node2 = LogisticsNode("2", {})
    node2.foam = 0.5
    coord.register_node(node1)
    coord.register_node(node2)
    assert coord.aggregate_foam() == 0.4
