"""Run with: python -m pytest -q"""
import numpy as np
import torch
from PIL import Image
from src.inference import prepare_input, composite_prediction, reconstruct
from src.masks import rectangle_mask, mask_coverage


class ConstantGenerator(torch.nn.Module):
    def forward(self, x):
        return torch.ones((x.shape[0], 3, x.shape[2], x.shape[3]), device=x.device)


def test_four_channel_contract():
    im = Image.new("RGB", (128, 128), (50, 100, 150))
    mask = rectangle_mask(seed=5)
    x, target, m = prepare_input(im, mask)
    assert x.shape == (1, 4, 128, 128)
    assert m.shape == (1, 1, 128, 128)
    assert torch.all(x[:, :3][m.expand_as(target) > 0] == 0)


def test_visible_pixels_preserved():
    im = Image.new("RGB", (128, 128), (30, 80, 120))
    mask = rectangle_mask(seed=5)
    x, target, m = prepare_input(im, mask)
    result = composite_prediction(ConstantGenerator()(x), x)
    visible = (m == 0).expand_as(result)
    assert torch.allclose(result[visible], target[visible])


def test_full_size_composite_keeps_visible_original():
    arr = np.arange(256 * 256 * 3, dtype=np.uint32).reshape(256, 256, 3).astype(np.uint8)
    image = Image.fromarray(arr)
    mask = rectangle_mask(size=(256, 256), seed=8)
    native, result = reconstruct(ConstantGenerator(), image, mask)
    assert native.size == (128, 128)
    assert result.size == image.size
    keep = np.asarray(mask) == 0
    assert np.array_equal(np.asarray(result)[keep], arr[keep])
    assert 0 < mask_coverage(mask) <= 0.4
