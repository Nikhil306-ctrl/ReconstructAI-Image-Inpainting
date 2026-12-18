# Reproducibility guide

## Run the public utility tests (CPU)

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

These tests use a synthetic generator and synthetic images; no GPU, dataset, trained weights or private notebook is required. They verify input shape and preservation of visible pixels, not the quality of a trained network.

## Environment
Google Colab with an NVIDIA T4 GPU, Python and PyTorch. Original data and checkpoints were stored in Google Drive, not Git.

## Expected data
- CelebA aligned image archive.
- Official CelebA identity and partition metadata.
- Reconstructed 20,000-image sampled subset, with 14k/3k/3k identity-disjoint train/validation/test splits.
- Experiment checkpoints for five baselines, optimized U-Net/GAN, and enhanced/stabilized/refined GAN phases.

Download or use CelebA only if eligible under the [official dataset terms](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html). The dataset's research-use and redistribution restrictions apply separately from the repository code license; this repository does not supply the raw dataset or trained checkpoints.

## Inference contract
1. Resize/crop to the training-aligned 128 × 128 domain.
2. Convert RGB to float [-1, 1].
3. Create a **binary** mask with 1 = missing, 0 = visible.
4. Replace missing normalized RGB pixels with zero.
5. Concatenate damaged RGB and mask: tensor shape N × 4 × 128 × 128.
6. Run the selected generator in eval/inference mode.
7. Composite generated pixels only inside the mask, preserving visible pixels.
8. For original-size display, preserve original pixels outside the original-size mask; upsample only the generated region.

Mask shape, normalization and compositing must be tested against the original notebook before deployment.

## Experiment artifacts
- Baseline: 90,000 test evaluations (five models, six masks, 3,000 images).
- Final comparison: 24,000 evaluations (ten variants, 400 images, rectangular/irregular masks at 10%, 25% and 40%). This is an exploratory comparison because test results informed development.
- Hair audit: 3,000 validation evaluations.
- Validation mask-coverage study: 5,120 evaluations.

The final comparison calculated all three metrics over masked regions: MAE, PSNR from each image's masked MSE, and the mean of the local SSIM map over masked positions. Metrics were computed in [0,1] pixel space after conversion/clamping. Historical results are not reproduced by the utility tests.

**Do not merge metrics across these protocols without stating the sample/mask differences.**

## Current repository status
Documentation and experiment history are available here. The complete training notebook, verified model-source package, full generated figures and production-ready app are **not yet published**. This repository is not currently a one-command reproduction of training or deployment.
