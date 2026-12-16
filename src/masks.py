"""Deterministic binary inpainting masks, white = missing."""
import numpy as np
from PIL import Image, ImageDraw


def rectangle_mask(size=(128, 128), coverage=0.15, seed=42):
    if not 0 < coverage <= 0.4:
        raise ValueError("coverage must be between 0 and 0.4")
    w, h = size
    rng = np.random.default_rng(seed)
    rw = max(1, round(w * np.sqrt(coverage)))
    rh = max(1, round(h * np.sqrt(coverage)))
    left = int(rng.integers(0, w - rw + 1))
    top = int(rng.integers(0, h - rh + 1))
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rectangle((left, top, left + rw - 1, top + rh - 1), fill=255)
    return mask


def mask_coverage(mask):
    return float((np.asarray(mask.convert("L")) > 127).mean())
