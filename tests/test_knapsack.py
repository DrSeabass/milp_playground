"""Tests for knapsack problem implementation."""

import pytest
import sys
from pathlib import Path

# Add parent directory to path so we can import src
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.knapsack import Item, KnapsackProblem, solve_knapsack


def test_simple_knapsack():
    """Test basic knapsack problem with known optimal solution."""
    items = [
        Item("item1", value=10, weight=5),
        Item("item2", value=40, weight=4),
        Item("item3", value=30, weight=6),
        Item("item4", value=50, weight=3)
    ]
    problem = KnapsackProblem(items=items, capacity=10)

    solution = solve_knapsack(problem)

    # Optimal solution should select item2 and item4 (value=90, weight=7)
    assert solution.total_value == 90
    assert solution.total_weight == 7
    assert len(solution.selected_items) == 2

    selected_names = {item.name for item in solution.selected_items}
    assert selected_names == {"item2", "item4"}


def test_knapsack_exact_capacity():
    """Test knapsack that uses exactly the full capacity."""
    items = [
        Item("A", value=60, weight=10),
        Item("B", value=100, weight=20),
        Item("C", value=120, weight=30)
    ]
    problem = KnapsackProblem(items=items, capacity=50)

    solution = solve_knapsack(problem)

    # Should select B and C (value=220, weight=50)
    assert solution.total_value == 220
    assert solution.total_weight == 50
    assert len(solution.selected_items) == 2

    selected_names = {item.name for item in solution.selected_items}
    assert selected_names == {"B", "C"}


def test_empty_knapsack():
    """Test knapsack with no items."""
    problem = KnapsackProblem(items=[], capacity=10)

    solution = solve_knapsack(problem)

    assert solution.total_value == 0
    assert solution.total_weight == 0
    assert len(solution.selected_items) == 0


def test_all_items_too_heavy():
    """Test when every item exceeds the capacity."""
    items = [
        Item("boulder", value=100, weight=50),
        Item("anvil", value=80, weight=40),
        Item("safe", value=200, weight=100),
    ]
    problem = KnapsackProblem(items=items, capacity=10)

    solution = solve_knapsack(problem)

    assert solution.total_value == 0
    assert solution.total_weight == 0
    assert len(solution.selected_items) == 0


def test_zero_value_items():
    """Test that zero-value items are not selected over valuable ones."""
    items = [
        Item("worthless_light", value=0, weight=1),
        Item("worthless_heavy", value=0, weight=5),
        Item("valuable", value=50, weight=3),
    ]
    problem = KnapsackProblem(items=items, capacity=10)

    solution = solve_knapsack(problem)

    # Should only select the valuable item
    assert solution.total_value == 50
    assert solution.total_weight == 3
    assert len(solution.selected_items) == 1

    selected_names = {item.name for item in solution.selected_items}
    assert selected_names == {"valuable"}


def test_all_zero_value_items():
    """Test when all items have zero value."""
    items = [
        Item("junk1", value=0, weight=1),
        Item("junk2", value=0, weight=2),
        Item("junk3", value=0, weight=3),
    ]
    problem = KnapsackProblem(items=items, capacity=10)

    solution = solve_knapsack(problem)

    # Any solution with value 0 is optimal; we just verify constraints
    assert solution.total_value == 0
    assert solution.total_weight <= 10