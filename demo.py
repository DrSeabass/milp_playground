#!/usr/bin/env python3
"""Demo script showcasing the knapsack problem solvers."""

from src.knapsack import solve_knapsack as solve_basic, display_problem as display_basic
from src.knapsack_generator import ItemDistribution, generate_knapsack_problem
from src.knapsack_weight_volume import (
    solve_knapsack as solve_weight_volume,
    display_problem as display_weight_volume,
)
from src.knapsack_weight_volume_generator import (
    ItemDistribution as WVItemDistribution,
    generate_knapsack_problem as generate_wv_problem,
)


def demo_basic_knapsack():
    """Demonstrate the basic 0/1 knapsack solver."""
    print("=" * 60)
    print("0/1 KNAPSACK PROBLEM")
    print("=" * 60)
    print()

    dist = ItemDistribution(
        value_mean=50.0,
        value_std=25.0,
        weight_mean=10.0,
        weight_std=5.0,
    )
    problem = generate_knapsack_problem(num_items=8, dist=dist)
    solution = solve_basic(problem)
    display_basic(problem, solution)


def demo_weight_volume_knapsack():
    """Demonstrate the weight/volume knapsack solver."""
    print("\n")
    print("=" * 60)
    print("WEIGHT/VOLUME KNAPSACK PROBLEM")
    print("=" * 60)
    print()

    dist = WVItemDistribution(
        value_mean=50.0,
        value_std=25.0,
        weight_mean=10.0,
        weight_std=5.0,
        volume_mean=8.0,
        volume_std=4.0,
    )
    problem = generate_wv_problem(num_items=8, dist=dist)
    solution = solve_weight_volume(problem)
    display_weight_volume(problem, solution)


if __name__ == "__main__":
    demo_basic_knapsack()
    demo_weight_volume_knapsack()
    print()
