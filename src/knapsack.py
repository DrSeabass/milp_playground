"""0/1 Knapsack problem modeling using PuLP."""

from dataclasses import dataclass
from typing import List
import pulp


@dataclass
class Item:
    """Represents an item with value and weight."""
    name: str
    value: int
    weight: int


@dataclass
class KnapsackProblem:
    """Defines a 0/1 knapsack problem instance."""
    items: List[Item]
    capacity: int


@dataclass
class KnapsackSolution:
    """Solution to a knapsack problem."""
    selected_items: List[Item]
    total_value: int
    total_weight: int


def create_knapsack_model(problem: KnapsackProblem) -> pulp.LpProblem:
    """Create a PuLP model for the knapsack problem."""
    model = pulp.LpProblem("Knapsack", pulp.LpMaximize)

    # Binary variables for each item (1 if selected, 0 if not)
    item_vars = {}
    for item in problem.items:
        item_vars[item.name] = pulp.LpVariable(f"select_{item.name}", cat='Binary')

    # Objective: maximize total value
    model += pulp.lpSum(item.value * item_vars[item.name] for item in problem.items)

    # Constraint: total weight must not exceed capacity
    model += pulp.lpSum(item.weight * item_vars[item.name] for item in problem.items) <= problem.capacity

    # Store variables for solution extraction
    model.item_vars = item_vars

    return model


def solve_knapsack(problem: KnapsackProblem) -> KnapsackSolution:
    """Solve the knapsack problem and return domain-specific solution."""
    model = create_knapsack_model(problem)

    # Solve the problem
    model.solve(pulp.PULP_CBC_CMD(msg=0))

    if model.status != pulp.LpStatusOptimal:
        raise ValueError(f"Solver failed with status: {pulp.LpStatus[model.status]}")

    # Extract solution
    selected_items = []
    total_value = 0
    total_weight = 0

    for item in problem.items:
        if model.item_vars[item.name].varValue == 1:
            selected_items.append(item)
            total_value += item.value
            total_weight += item.weight

    return KnapsackSolution(
        selected_items=selected_items,
        total_value=total_value,
        total_weight=total_weight
    )


def display_problem(problem: KnapsackProblem, solution: KnapsackSolution) -> None:
    """Display a knapsack problem instance and its solution."""
    print(f"Capacity: {problem.capacity}")
    print("\n--- SOLUTION ---")
    print(f"Total Value:  {solution.total_value}")
    print(f"Total Weight: {solution.total_weight} / {problem.capacity}")
    print(f"Items Selected: {len(solution.selected_items)}")
    for item in solution.selected_items:
        print(f"  - {item.name}: value={item.value}, weight={item.weight}")

    print("\n--- ALL ITEMS ---")
    for item in problem.items:
        selected = "*" if item in solution.selected_items else " "
        print(f"  [{selected}] {item.name}: value={item.value}, weight={item.weight}")