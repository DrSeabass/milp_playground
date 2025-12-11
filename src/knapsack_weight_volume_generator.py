"""Random instance generator for weight/volume knapsack problems."""

import random
from dataclasses import dataclass
from typing import Optional

from src.knapsack_weight_volume import Item, KnapsackProblem


@dataclass
class ItemDistribution:
    """Configuration for randomly generating item attributes."""
    value_mean: float = 50.0
    value_std: float = 20.0
    weight_mean: float = 10.0
    weight_std: float = 5.0
    volume_mean: float = 10.0
    volume_std: float = 5.0


def generate_item(name: str, dist: ItemDistribution) -> Item:
    """Generate a single random item based on distribution parameters.

    Values are sampled from normal distributions and clamped to be >= 1.
    """
    value = max(1, int(random.gauss(dist.value_mean, dist.value_std)))
    weight = max(1, int(random.gauss(dist.weight_mean, dist.weight_std)))
    volume = max(1, int(random.gauss(dist.volume_mean, dist.volume_std)))
    return Item(name=name, value=value, weight=weight, volume=volume)


def generate_items(num_items: int, dist: ItemDistribution) -> list[Item]:
    """Generate a list of random items."""
    return [generate_item(f"item_{i}", dist) for i in range(num_items)]


def generate_knapsack_problem(
    num_items: int,
    dist: Optional[ItemDistribution] = None,
    weight_capacity: Optional[int] = None,
    volume_capacity: Optional[int] = None,
) -> KnapsackProblem:
    """Generate a random knapsack problem instance.

    Args:
        num_items: Number of items to generate.
        dist: Distribution parameters for item generation. Uses defaults if None.
        weight_capacity: Knapsack weight capacity. If None, defaults to half
                         the total weight of generated items.
        volume_capacity: Knapsack volume capacity. If None, defaults to half
                         the total volume of generated items.

    Returns:
        A KnapsackProblem instance with randomly generated items.
    """
    if dist is None:
        dist = ItemDistribution()

    items = generate_items(num_items, dist)

    if weight_capacity is None:
        total_weight = sum(item.weight for item in items)
        weight_capacity = max(1, total_weight // 2)

    if volume_capacity is None:
        total_volume = sum(item.volume for item in items)
        volume_capacity = max(1, total_volume // 2)

    return KnapsackProblem(
        items=items,
        weight_capacity=weight_capacity,
        volume_capacity=volume_capacity
    )
