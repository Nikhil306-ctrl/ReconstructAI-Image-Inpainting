# Reproducibility guide

## Environment
Google Colab with an NVIDIA T4 GPU, Python and PyTorch. Original data and checkpoints were stored in Google Drive, not Git.

## Expected data
- CelebA aligned image archive.
- Official CelebA identity and partition metadata.
- Reconstructed 20,000-image sampled subset, with 14k/3k/3k identity-disjoint train/validation/test splits.
- Experiment checkpoints for five baselines, optimized U-Net/GAN, and enhanced/stabilized/refined GAN phases.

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
- Final comparison: 24,000 evaluations (ten variants, six masks, 400 images).
- Hair audit: 3,000 validation evaluations.
- Validation mask-coverage study: 5,120 evaluations.

**Do not merge metrics across these protocols without stating the sample/mask differences.**

## Current repository status
Documentation and experiment history are available here. The complete training notebook, verified model-source package, full generated figures and production-ready app are **not yet published**. This repository is not currently a one-command reproduction of training or deployment.
