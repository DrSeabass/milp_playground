"""Tests for knapsack problem with weight and volume constraints."""

import sys
from pathlib import Path

# Add parent directory to path so we can import src
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.knapsack_weight_volume import Item, KnapsackProblem, solve_knapsack


def test_simple_weight_volume_knapsack():
    """Test basic weight/volume knapsack with known optimal solution."""
    items = [
        Item("gold_bar", value=100, weight=10, volume=1),
        Item("painting", value=80, weight=2, volume=8),
        Item("laptop", value=50, weight=3, volume=4),
        Item("jewelry", value=60, weight=1, volume=1),
    ]
    problem = KnapsackProblem(items=items, weight_capacity=12, volume_capacity=10)

    solution = solve_knapsack(problem)

    # With weight=12, volume=10 constraints:
    # gold_bar(w=10,v=1) + painting(w=2,v=8) = w=12, v=9, value=180 (optimal)
    assert solution.total_value == 180
    assert solution.total_weight <= 12
    assert solution.total_volume <= 10

    selected_names = {item.name for item in solution.selected_items}
    assert selected_names == {"gold_bar", "painting"}


def test_weight_constrained():
    """Test case where weight is the binding constraint."""
    items = [
        Item("heavy_valuable", value=100, weight=10, volume=1),
        Item("light_cheap", value=10, weight=1, volume=1),
    ]
    # Plenty of volume, but limited weight
    problem = KnapsackProblem(items=items, weight_capacity=10, volume_capacity=100)

    solution = solve_knapsack(problem)

    # Should select heavy_valuable (fills weight capacity)
    assert solution.total_value == 100
    assert solution.total_weight == 10
    assert solution.total_volume == 1


def test_volume_constrained():
    """Test case where volume is the binding constraint."""
    items = [
        Item("bulky_valuable", value=100, weight=1, volume=10),
        Item("compact_cheap", value=10, weight=1, volume=1),
    ]
    # Plenty of weight capacity, but limited volume
    problem = KnapsackProblem(items=items, weight_capacity=100, volume_capacity=10)

    solution = solve_knapsack(problem)

    # Should select bulky_valuable (fills volume capacity)
    assert solution.total_value == 100
    assert solution.total_weight == 1
    assert solution.total_volume == 10


def test_both_constraints_tight():
    """Test where both constraints are near their limits."""
    items = [
        Item("A", value=50, weight=5, volume=5),
        Item("B", value=50, weight=5, volume=5),
        Item("C", value=30, weight=3, volume=7),
    ]
    problem = KnapsackProblem(items=items, weight_capacity=10, volume_capacity=10)

    solution = solve_knapsack(problem)

    # A + B: weight=10, volume=10, value=100 (both constraints exactly met)
    # A + C: weight=8, volume=12 (exceeds volume)
    # B + C: weight=8, volume=12 (exceeds volume)
    assert solution.total_value == 100
    assert solution.total_weight == 10
    assert solution.total_volume == 10

    selected_names = {item.name for item in solution.selected_items}
    assert selected_names == {"A", "B"}


def test_empty_knapsack():
    """Test knapsack with no items."""
    problem = KnapsackProblem(items=[], weight_capacity=10, volume_capacity=10)

    solution = solve_knapsack(problem)

    assert solution.total_value == 0
    assert solution.total_weight == 0
    assert solution.total_volume == 0
    assert len(solution.selected_items) == 0


def test_no_items_fit():
    """Test when no items can fit due to constraints."""
    items = [
        Item("too_heavy", value=100, weight=20, volume=1),
        Item("too_bulky", value=100, weight=1, volume=20),
    ]
    problem = KnapsackProblem(items=items, weight_capacity=10, volume_capacity=10)

    solution = solve_knapsack(problem)

    assert solution.total_value == 0
    assert solution.total_weight == 0
    assert solution.total_volume == 0
    assert len(solution.selected_items) == 0
