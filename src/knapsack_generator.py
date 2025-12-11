"""Random instance generator for 0/1 knapsack problems."""

import random
from dataclasses import dataclass
from typing import Optional

from src.knapsack import Item, KnapsackProblem


@dataclass
class ItemDistribution:
    """Configuration for randomly generating item attributes."""
    value_mean: float = 50.0
    value_std: float = 20.0
    weight_mean: float = 10.0
    weight_std: float = 5.0


def generate_item(name: str, dist: ItemDistribution) -> Item:
    """Generate a single random item based on distribution parameters.

    Values are sampled from normal distributions and clamped to be >= 1.
    """
    value = max(1, int(random.gauss(dist.value_mean, dist.value_std)))
    weight = max(1, int(random.gauss(dist.weight_mean, dist.weight_std)))
    return Item(name=name, value=value, weight=weight)


def generate_items(num_items: int, dist: ItemDistribution) -> list[Item]:
    """Generate a list of random items."""
    return [generate_item(f"item_{i}", dist) for i in range(num_items)]


def generate_knapsack_problem(
    num_items: int,
    dist: Optional[ItemDistribution] = None,
    capacity: Optional[int] = None,
) -> KnapsackProblem:
    """Generate a random knapsack problem instance.

    Args:
        num_items: Number of items to generate.
        dist: Distribution parameters for item generation. Uses defaults if None.
        capacity: Knapsack capacity. If None, defaults to half the total weight
                  of generated items.

    Returns:
        A KnapsackProblem instance with randomly generated items.
    """
    if dist is None:
        dist = ItemDistribution()

    items = generate_items(num_items, dist)

    if capacity is None:
        total_weight = sum(item.weight for item in items)
        capacity = max(1, total_weight // 2)

    return KnapsackProblem(items=items, capacity=capacity)
