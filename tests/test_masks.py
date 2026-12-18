"""Synthetic tests for deterministic binary rectangle masks."""
import numpy as np
from src.masks import rectangle_mask, mask_coverage


def test_rectangle_mask_is_seed_reproducible_and_binary():
    first = np.asarray(rectangle_mask(size=(96, 160), coverage=0.25, seed=17))
    second = np.asarray(rectangle_mask(size=(96, 160), coverage=0.25, seed=17))
    assert first.shape == (160, 96)
    assert np.array_equal(first, second)
    assert set(np.unique(first)) == {0, 255}


def test_rectangle_mask_coverage_close_to_requested_fraction():
    for requested in (0.10, 0.25, 0.40):
        mask = rectangle_mask(size=(128, 128), coverage=requested, seed=21)
        # Integer rectangle dimensions introduce a small rounding error.
        assert abs(mask_coverage(mask) - requested) <= 0.01


def test_rectangle_mask_rejects_invalid_coverage():
    for invalid in (0, -0.1, 0.41, 1):
        try:
            rectangle_mask(coverage=invalid)
        except ValueError:
            continue
        raise AssertionError(f"Expected invalid coverage {invalid} to fail")
