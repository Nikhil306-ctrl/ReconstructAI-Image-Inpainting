<div align="center">

![ReconstructAI banner](assets/banner.svg)

# ReconstructAI
### Intelligent Image Inpainting with Convolutional Autoencoders and Conditional GANs

**Five architecture families · Ten experimental variants · 20,000 aligned face images**

![PyTorch](https://img.shields.io/badge/Framework-PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![Data](https://img.shields.io/badge/Dataset-CelebA%20subset-0F766E)
![Research](https://img.shields.io/badge/Experiments-Completed-2563EB)
![Demo](https://img.shields.io/badge/Web%20demo-Quality%20review%20pending-D97706)

</div>

## Overview

ReconstructAI studies the reconstruction of masked facial-image regions using models **trained from scratch**, progressing from convolutional baselines to a gated, context-aware conditional GAN. The objective is to generate *plausible* missing content while retaining observed pixels—not to guarantee recovery of the original appearance.

**Current status:** Model experiments and comparative evaluation completed. A Gradio prototype runs inference, but external-image reconstruction quality has **not passed acceptance testing**. We are investigating blurry and distorted outputs before calling the application production-ready.

## Research pipeline

```mermaid
flowchart LR
    A[Aligned RGB image] --> B[Rectangle or irregular mask]
    B --> C[Damaged RGB plus binary mask]
    C --> D[Generator prediction]
    D --> E[Composite missing pixels]
    E --> F[Masked-region evaluation]
```

## Dataset

[CelebA](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html) contains 202,599 aligned face images and 10,177 identities. The project selected a **20,000-image subset**, with official identity-disjoint splits.

| Split | Images |
|---|---:|
| Train | 14,000 |
| Validation | 3,000 |
| Test | 3,000 |

Images are processed at **128 × 128 RGB**. Missing pixels are represented by a fourth binary mask channel (1 = missing).

## Architectures and variants

Five baseline families: **custom CNN, convolutional autoencoder, U-Net, variational autoencoder, and conditional GAN**.

The comparative study additionally includes an optimized U-Net and four successive GAN configurations:

1. Baseline conditional GAN.
2. Optimized GAN — SSIM/edge-aware objectives.
3. Enhanced GAN — gated convolutions, dilated residual processing, simplified masked attention, global/local discrimination.
4. Stabilized GAN — stabilization training and verified checkpoint recovery.
5. Targeted refinement GAN — region-aware masking, texture and boundary objectives.

## Comparative results

The final comparative subset evaluated **10 variants × 400 test images × 6 mask conditions = 24,000 reconstructions**.

| Model | Masked MAE ↓ | PSNR (dB) ↑ | SSIM ↑ |
|---|---:|---:|---:|
| Custom CNN | 0.09616 | 17.62 | 0.4920 |
| Convolutional autoencoder | 0.10368 | 17.07 | 0.4700 |
| U-Net | 0.09888 | 17.39 | 0.4875 |
| VAE | 0.09946 | 17.42 | 0.4991 |
| Baseline conditional GAN | 0.09852 | 17.52 | 0.4829 |
| Optimized U-Net | 0.09449 | 17.61 | 0.5088 |
| Optimized GAN | 0.09364 | 17.80 | 0.5074 |
| Enhanced GAN | 0.08837 | 18.19 | 0.5482 |
| Stabilized GAN | 0.08088 | 18.60 | 0.5684 |
| **Targeted refinement GAN** | **0.07771** | **18.95** | **0.5855** |

These scores reflect masked-region agreement on this evaluation subset. They **do not establish perceptual realism or reliable performance on arbitrary user-uploaded portraits**. Earlier test results informed development; later test-subset results should be interpreted as exploratory.

## Source code and testing

The repository now includes a reusable, **model-independent inference core**:

```text
ReconstructAI/
├── assets/banner.svg
├── src/
│   ├── __init__.py
│   ├── inference.py
│   └── masks.py
├── tests/test_inference.py
├── docs/
├── requirements.txt
└── README.md
```

### Install and test

```bash
git clone https://github.com/Nikhil306-ctrl/ReconstructAI-Image-Inpainting.git
cd ReconstructAI-Image-Inpainting
python -m pip install -r requirements.txt
python -m pytest -q
```

### Inference API

`src.inference.reconstruct(model, image, mask, device)` accepts a **loaded, compatible trained PyTorch generator**, a PIL RGB image and a PIL binary mask. It returns a native 128 × 128 reconstruction and an original-resolution composite that keeps visible source pixels unchanged.

**Important:** The repository does not yet include a complete trained-model loader, architecture definitions or downloadable checkpoints. Therefore it is **not yet an end-to-end runnable trained-model application**. The included tests use a synthetic generator to check the preprocessing and pixel-preservation contract, not model quality.

## Documentation

- [Complete experiment history](docs/EXPERIMENT_LOG.md)
- [Limitations, faculty review and next steps](docs/LIMITATIONS_AND_REVIEW.md)
- [Reproducibility and inference contract](docs/REPRODUCIBILITY.md)

## Web demonstration — work in progress

The prototype has three tabs: Smart Reconstruction, Model Comparison, and Research Dashboard. The Gradio application has run successfully, but manual-mask results on external portraits exposed substantial blur and distortion. Direct model-inference parity with the training pipeline was confirmed on one validation example; **end-to-end brush handling and external-image generalization remain under investigation**.

The repository includes tested inference utilities but does **not yet** contain the full verified training source, generator architecture/checkpoint loader, generated datasets, or a validated deployable app. They should not be represented as published or reproducible here until added and tested.

## Limitations and responsible use

Native generation is limited to 128 × 128. Details such as glasses, hair strands, skin texture, expression and identity may be inaccurate. Some regions (including neck, frames/accessories and complex backgrounds) lack targeted validation. Inpainting synthesizes plausible pixels rather than retrieving factual hidden content.

CelebA images and model weights are not redistributed here. Use only portraits for which appropriate rights and consent exist.
