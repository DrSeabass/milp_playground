"""0/1 Knapsack problem with weight and volume constraints using PuLP.

A variant of the classic knapsack where the thief must consider both
the weight they can carry and the volume of their bag.
"""

from dataclasses import dataclass
from typing import List
import pulp


@dataclass
class Item:
    """Represents an item with value, weight, and volume."""
    name: str
    value: int
    weight: int
    volume: int


@dataclass
class KnapsackProblem:
    """Defines a knapsack problem with weight and volume constraints."""
    items: List[Item]
    weight_capacity: int
    volume_capacity: int


@dataclass
class KnapsackSolution:
    """Solution to a weight/volume knapsack problem."""
    selected_items: List[Item]
    total_value: int
    total_weight: int
    total_volume: int


def create_knapsack_model(problem: KnapsackProblem) -> pulp.LpProblem:
    """Create a PuLP model for the weight/volume knapsack problem."""
    model = pulp.LpProblem("Knapsack_Weight_Volume", pulp.LpMaximize)

    # Binary variables for each item (1 if selected, 0 if not)
    item_vars = {}
    for item in problem.items:
        item_vars[item.name] = pulp.LpVariable(f"select_{item.name}", cat='Binary')

    # Objective: maximize total value
    model += pulp.lpSum(item.value * item_vars[item.name] for item in problem.items)

    # Constraint: total weight must not exceed weight capacity
    model += (
        pulp.lpSum(item.weight * item_vars[item.name] for item in problem.items)
        <= problem.weight_capacity,
        "weight_constraint"
    )

    # Constraint: total volume must not exceed volume capacity
    model += (
        pulp.lpSum(item.volume * item_vars[item.name] for item in problem.items)
        <= problem.volume_capacity,
        "volume_constraint"
    )

    # Store variables for solution extraction
    model.item_vars = item_vars

    return model


def solve_knapsack(problem: KnapsackProblem) -> KnapsackSolution:
    """Solve the weight/volume knapsack problem and return domain-specific solution."""
    model = create_knapsack_model(problem)

    # Solve the problem
    model.solve(pulp.PULP_CBC_CMD(msg=0))

    if model.status != pulp.LpStatusOptimal:
        raise ValueError(f"Solver failed with status: {pulp.LpStatus[model.status]}")

    # Extract solution
    selected_items = []
    total_value = 0
    total_weight = 0
    total_volume = 0

    for item in problem.items:
        if model.item_vars[item.name].varValue == 1:
            selected_items.append(item)
            total_value += item.value
            total_weight += item.weight
            total_volume += item.volume

    return KnapsackSolution(
        selected_items=selected_items,
        total_value=total_value,
        total_weight=total_weight,
        total_volume=total_volume
    )


def display_problem(problem: KnapsackProblem, solution: KnapsackSolution) -> None:
    """Display a knapsack problem instance and its solution."""
    print(f"Weight Capacity: {problem.weight_capacity}")
    print(f"Volume Capacity: {problem.volume_capacity}")
    print("\n--- SOLUTION ---")
    print(f"Total Value:  {solution.total_value}")
    print(f"Total Weight: {solution.total_weight} / {problem.weight_capacity}")
    print(f"Total Volume: {solution.total_volume} / {problem.volume_capacity}")
    print(f"Items Selected: {len(solution.selected_items)}")
    for item in solution.selected_items:
        print(
            f"  - {item.name}: value={item.value}, "
            f"weight={item.weight}, volume={item.volume}"
        )

    print("\n--- ALL ITEMS ---")
    for item in problem.items:
        selected = "*" if item in solution.selected_items else " "
        print(
            f"  [{selected}] {item.name}: value={item.value}, "
            f"weight={item.weight}, volume={item.volume}"
        )
