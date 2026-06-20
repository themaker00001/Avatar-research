"""
diversity_sampler.py

The "representational diversity" half of the research question.

Two sampling strategies are compared:
  - uniform_random: pick each attribute value uniformly at random per avatar
    (the naive baseline most simple avatar makers use implicitly).
  - stratified_diverse: across a *batch* of N avatars, actively balance
    attribute value frequencies so the batch's distribution is closer to
    uniform coverage than what random sampling would produce by chance.

Diversity of a generated batch is measured with normalized Shannon entropy
per attribute, averaged across attributes. Entropy = 1.0 means every value
for that attribute appeared equally often in the batch; entropy closer to 0
means the batch is dominated by a few values.
"""

import math
import random
from collections import Counter
from typing import Dict, List

from .taxonomy import ATTRIBUTES, attribute_names


def uniform_random_batch(n: int, seed: int | None = None) -> List[Dict[str, str]]:
    rng = random.Random(seed)
    batch = []
    for _ in range(n):
        avatar = {attr: rng.choice(values) for attr, values in ATTRIBUTES.items()}
        batch.append(avatar)
    return batch


def stratified_diverse_batch(n: int, seed: int | None = None) -> List[Dict[str, str]]:
    """
    For each attribute, build a value queue that cycles through all
    possible values as evenly as possible (round-robin, reshuffled each
    cycle), instead of drawing i.i.d. uniform each time. This guarantees
    near-perfectly even coverage per attribute across the batch, which is
    the explicit goal of this strategy.
    """
    rng = random.Random(seed)
    queues: Dict[str, List[str]] = {}
    for attr, values in ATTRIBUTES.items():
        # Build enough shuffled repetitions of the value list to cover n draws.
        reps = math.ceil(n / len(values))
        cycle: List[str] = []
        for _ in range(reps):
            shuffled = values[:]
            rng.shuffle(shuffled)
            cycle.extend(shuffled)
        queues[attr] = cycle[:n]

    batch = []
    for i in range(n):
        avatar = {attr: queues[attr][i] for attr in ATTRIBUTES}
        batch.append(avatar)
    rng.shuffle(batch)
    return batch


def normalized_entropy(values: List[str], possible_value_count: int) -> float:
    """Shannon entropy of the observed value distribution, normalized to
    [0, 1] by dividing by the max possible entropy (log2 of the number of
    possible distinct values for that attribute)."""
    if not values:
        return 0.0
    counts = Counter(values)
    total = len(values)
    entropy = -sum(
        (c / total) * math.log2(c / total) for c in counts.values()
    )
    max_entropy = math.log2(possible_value_count) if possible_value_count > 1 else 1
    return entropy / max_entropy if max_entropy > 0 else 0.0


def batch_diversity_report(batch: List[Dict[str, str]]) -> Dict[str, float]:
    """Returns per-attribute normalized entropy plus an overall average."""
    report = {}
    for attr in attribute_names():
        values = [avatar[attr] for avatar in batch]
        report[attr] = round(normalized_entropy(values, len(ATTRIBUTES[attr])), 4)
    report["_average"] = round(sum(report.values()) / len(report), 4)
    return report


if __name__ == "__main__":
    n = 60
    random_batch = uniform_random_batch(n, seed=1)
    diverse_batch = stratified_diverse_batch(n, seed=1)

    print(f"Uniform random batch (n={n}) diversity:")
    print(batch_diversity_report(random_batch))
    print(f"\nStratified diverse batch (n={n}) diversity:")
    print(batch_diversity_report(diverse_batch))
