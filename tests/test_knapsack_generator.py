"""Tests for 0/1 knapsack random instance generator."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.knapsack import solve_knapsack
from src.knapsack_generator import (
    ItemDistribution,
    generate_item,
    generate_items,
    generate_knapsack_problem,
)


def test_generate_item_basic():
    """Test that generated items have valid attributes."""
    dist = ItemDistribution()
    item = generate_item("test", dist)

    assert item.name == "test"
    assert item.value >= 1
    assert item.weight >= 1


def test_generate_items_count():
    """Test that correct number of items are generated."""
    items = generate_items(10, ItemDistribution())
    assert len(items) == 10


def test_generate_items_unique_names():
    """Test that generated items have unique names."""
    items = generate_items(20, ItemDistribution())
    names = [item.name for item in items]
    assert len(names) == len(set(names))


def test_generate_problem_default_capacity():
    """Test that default capacity is half of total weight."""
    dist = ItemDistribution(weight_mean=10.0, weight_std=0.0)
    problem = generate_knapsack_problem(10, dist=dist)

    total_weight = sum(item.weight for item in problem.items)
    assert problem.capacity == total_weight // 2


def test_generate_problem_explicit_capacity():
    """Test that explicit capacity is respected."""
    problem = generate_knapsack_problem(10, capacity=42)
    assert problem.capacity == 42


def test_generate_problem_custom_distribution():
    """Test that custom distribution affects generated values."""
    # High value, low weight items
    dist = ItemDistribution(
        value_mean=100.0,
        value_std=5.0,
        weight_mean=5.0,
        weight_std=1.0,
    )
    items = generate_items(50, dist)

    avg_value = sum(item.value for item in items) / len(items)
    avg_weight = sum(item.weight for item in items) / len(items)

    # With 50 samples, averages should be reasonably close to means
    assert 80 < avg_value < 120
    assert 3 < avg_weight < 7


def test_generated_problem_is_solvable():
    """Test that generated problems can be solved."""
    problem = generate_knapsack_problem(20)
    solution = solve_knapsack(problem)

    assert solution.total_weight <= problem.capacity
    assert solution.total_value >= 0


def test_zero_std_produces_uniform_items():
    """Test that zero standard deviation produces uniform items."""
    dist = ItemDistribution(
        value_mean=50.0,
        value_std=0.0,
        weight_mean=10.0,
        weight_std=0.0,
    )
    items = generate_items(10, dist)

    for item in items:
        assert item.value == 50
        assert item.weight == 10
