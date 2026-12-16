"""Model-independent inference contract used by ReconstructAI.

A trained PyTorch generator must be provided by the caller. This module does
not silently substitute an untrained model for a missing checkpoint.
"""
from __future__ import annotations
import numpy as np
import torch
from PIL import Image


def prepare_input(image: Image.Image, mask: Image.Image, device="cpu"):
    """Return 4-channel model input, clean RGB tensor and binary mask.

    Mask convention: white=missing, black=visible.
    """
    rgb = np.asarray(image.convert("RGB").resize((128, 128), Image.Resampling.LANCZOS), dtype=np.float32)
    m = np.asarray(mask.convert("L").resize((128, 128), Image.Resampling.NEAREST), dtype=np.uint8)
    rgb_tensor = torch.from_numpy(rgb / 127.5 - 1).permute(2, 0, 1).unsqueeze(0).to(device)
    mask_tensor = torch.from_numpy((m > 127).astype(np.float32)).unsqueeze(0).unsqueeze(0).to(device)
    damaged = rgb_tensor * (1 - mask_tensor)
    return torch.cat([damaged, mask_tensor], dim=1), rgb_tensor, mask_tensor


def composite_prediction(prediction: torch.Tensor, model_input: torch.Tensor):
    """Preserve observed pixels; replace missing pixels with generator output."""
    if prediction.ndim != 4 or prediction.shape[1] != 3:
        raise ValueError("Generator output must be N×3×H×W")
    if model_input.ndim != 4 or model_input.shape[1] != 4:
        raise ValueError("Model input must be N×4×H×W")
    mask = model_input[:, 3:4]
    return prediction * mask + model_input[:, :3] * (1 - mask)


def to_pil(output: torch.Tensor) -> Image.Image:
    arr = ((output.detach().float().cpu()[0].clamp(-1, 1).permute(1, 2, 0).numpy() + 1) * 127.5)
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8), mode="RGB")


@torch.inference_mode()
def reconstruct(model, image: Image.Image, mask: Image.Image, device="cpu"):
    """Return native 128px reconstruction and high-res original-pixel-preserving composite.

    The high-res missing region is an upsampled 128px prediction; it cannot
    recover detail beyond the model's native resolution.
    """
    x, _, _ = prepare_input(image, mask, device=device)
    model.eval()
    prediction = model(x)
    if isinstance(prediction, (tuple, list)):
        prediction = prediction[0]
    native = to_pil(composite_prediction(prediction, x))
    original = image.convert("RGB")
    large_prediction = native.resize(original.size, Image.Resampling.BICUBIC)
    full_mask = mask.convert("L").resize(original.size, Image.Resampling.NEAREST).point(lambda p: 255 if p > 127 else 0)
    preserved = Image.composite(large_prediction, original, full_mask)
    return native, preserved
