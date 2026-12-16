<div align="center">

# ReconstructAI
### Learning to reconstruct what is missing

**Image inpainting · Generative learning · Comparative research**

![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C?logo=pytorch&logoColor=white)
![Models](https://img.shields.io/badge/Architectures-5-2563EB)
![Dataset](https://img.shields.io/badge/CelebA-20%2C000%20images-0F766E)
![Status](https://img.shields.io/badge/Experiments-In%20progress-64748B)

</div>

## Research objective

Reconstruct plausible missing facial regions while preserving visible pixels. Compare five architectures trained from scratch to study spatial reconstruction, latent representations, skip connections and adversarial learning.

## Model comparison

| Architecture | Research role |
|---|---|
| Custom dilated CNN | Direct spatial reconstruction |
| Convolutional autoencoder | Compressed feature representation |
| U-Net | Multiscale spatial detail |
| Variational autoencoder | Probabilistic latent representation |
| Conditional GAN | Adversarial reconstruction with U-Net generator and patch discriminator |

## Workflow

```mermaid
flowchart LR
 A[Clean image] --> B[Mask generation]
 B --> C[Damaged RGB + mask]
 C --> D[Five independent experiments]
 D --> E[Composite reconstruction]
 E --> F[Held-out evaluation]
```

## Verified dataset audit

Source: [CelebA](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html). The original archive contains 202,599 images and 10,177 identities. The selected subset uses official identity-disjoint partitions.

| Split | Images | Identities |
|---|---:|---:|
| Training | 14,000 | 6,274 |
| Validation | 3,000 | 887 |
| Testing | 3,000 | 884 |
| **Total** | **20,000** | **8,045** |

Resolution: 128 × 128 RGB. Sampling seed: 42. No identity overlap across splits. Rectangular and irregular masks target nominal missing areas of 10%, 25% and 40%.

## Evaluation protocol

Select checkpoints using validation masked MAE. Compare models on identical held-out images and deterministic masks using masked MAE, PSNR, SSIM, visual quality and inference latency. Report actual mask coverage for irregular masks.

## Results

Experiments are in progress. Final test metrics, reconstruction galleries and model rankings will be published after verification.

## Reproducibility

The experimental environment is Python, PyTorch and Google Colab with a Tesla T4 GPU. Initial training budget: five epochs per configuration, with mixed precision and persistent checkpoints. Source code, notebook, evaluation artifacts and demo are pending publication.

## Limitations and responsible use

Inpainting produces plausible content, not guaranteed recovery of the original hidden appearance. Evaluation is limited to aligned celebrity faces and synthetic masks. Pixel metrics alone cannot establish perceptual realism.

CelebA images are not redistributed here and remain subject to their original research-use terms. The repository code license does not extend to the dataset.
