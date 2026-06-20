"""
baseline.py

Convenience re-exports of the "naive" comparators used across both
research questions, so evaluation code can import one thing instead of
reaching into color_harmony / diversity_sampler directly.
"""

from .color_harmony import generate_random_baseline_palette
from .diversity_sampler import uniform_random_batch

__all__ = ["generate_random_baseline_palette", "uniform_random_batch"]
