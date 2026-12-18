<div align="center">

![ReconstructAI — Intelligent Image Inpainting](assets/banner.svg)

**Reconstruct missing image regions. Preserve the visible world.**

[![PyTorch](https://img.shields.io/badge/PyTorch-Research-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
![Models](https://img.shields.io/badge/Variants-10-6478cf)
![Dataset](https://img.shields.io/badge/CelebA-20%2C000%20images-1e9b96)
![Status](https://img.shields.io/badge/Demo-Under%20validation-dc9a32)

**[Results](#results) · [Architecture](#architecture) · [Methodology](#research-methodology) · [Source](#repository-and-code) · [Limitations](#limitations)**

</div>

---

## What is ReconstructAI?

A comparative academic team research project investigating **image inpainting using convolutional autoencoders and conditional GANs**. Five model families were developed into ten experimental variants, with particular attention to reconstructing masked regions while preserving observed pixels.

### Project at a glance

- **My contribution (Nikhil Vijapur):** Worked across the team research lifecycle, including dataset preparation, mask/input design, model development and refinement, evaluation, visual diagnostics and research documentation.
- **Main result:** Phase 5 reached masked MAE **0.07771**, masked PSNR **18.95 dB** and masked SSIM **0.5855** on the exploratory 400-image comparison across six mask conditions. These are historical notebook results, not a new independent training run.
- **Engineering:** Four-channel PyTorch inference utilities, deterministic rectangle masks and synthetic contract tests for preserving visible pixels.
- **Try it:** [Run the public utility tests](#clone-and-test-the-inference-utilities) or read the [reproducibility guide](docs/REPRODUCIBILITY.md). Trained weights and the complete training notebook are not published; the full model cannot be reproduced from this checkout alone.

![Reconstruction pipeline](assets/pipeline.svg)

## Reconstruction gallery · real notebook outputs

Six mixed-region examples from the executed Colab notebook, showing **Original → Masked → Phase 5 reconstruction**. The samples include eyes, mouth, cheek, hair, irregular eye masks and jaw. These are model outputs, not AI-generated replacements; reconstruction quality varies by mask.

![ReconstructAI original, masked and Phase 5 reconstructed examples](examples/real_reconstructions.jpg)

[View the gallery at full size](examples/real_reconstructions.jpg) · [Gallery provenance and limitations](examples/GALLERY.md)

### Research at a glance

| Dataset | Experiments | Evaluation | Best masked MAE |
|:--:|:--:|:--:|:--:|
| **20,000** aligned CelebA images | **10** variants | **24,000** final-subset reconstructions | **0.07771** |

> **Current limitation:** The prototype web application runs inference, but blurry and distorted results on user-uploaded images have **not** passed visual acceptance testing. Stronger average metrics do not mean all reconstructions look realistic.

## Results

![Model comparison dashboard — all ten variants](assets/model_dashboard.svg)

Final comparative subset: **400 test images × 6 mask conditions × 10 variants**. Mask conditions are rectangular and irregular masks at 10%, 25% and 40% coverage. MAE, PSNR and SSIM are calculated on masked regions using pixels converted/clamped to [0,1]; PSNR is based on each image's masked MSE, and SSIM averages the local SSIM map over masked positions. Lower MAE is better. This subset is exploratory because test results were consulted during development.

| Architecture / variant | Masked MAE ↓ | Masked PSNR (dB) ↑ | Masked SSIM ↑ |
|---|---:|---:|---:|
| Custom CNN | 0.09616 | 17.62 | 0.4920 |
| Convolutional autoencoder | 0.10368 | 17.07 | 0.4700 |
| U-Net | 0.09888 | 17.39 | 0.4875 |
| VAE | 0.09946 | 17.42 | 0.4991 |
| Baseline conditional GAN | 0.09852 | 17.52 | 0.4829 |
| Optimized U-Net | 0.09449 | 17.61 | 0.5088 |
| Optimized GAN | 0.09364 | 17.80 | 0.5074 |
| Enhanced GAN — Phase 3 | 0.08837 | 18.19 | 0.5482 |
| Stabilized GAN — Phase 4 | 0.08088 | 18.60 | 0.5684 |
| **Targeted refinement GAN — Phase 5** | **0.07771** | **18.95** | **0.5855** |

The 480-reconstruction multi-region diagnostic found Phase 5 had lower masked MAE than Phase 4 in **77.5%** of cases. That diagnostic does not establish perceptual fidelity.

## Architecture

The project uses a shared **4-channel masked-image input**, with the generated RGB composited only in the missing region. Explore the actual research design and model progression:

| Pipeline | Autoencoder | U-Net | Conditional GAN |
|:--:|:--:|:--:|:--:|
| Mask → generator → composite | Encoder → bottleneck → decoder | Encoder ↔ skip connections ↔ decoder | Generator + adversarial discriminator |

**[Open the four architecture diagrams and detailed explanations](docs/ARCHITECTURES.md)**

### Model development

```mermaid
flowchart LR
    A["Baseline GAN<br/>MAE 0.09852"] --> B["Optimized GAN<br/>0.09364"]
    B --> C["Phase 3 · Enhanced<br/>0.08837"]
    C --> D["Phase 4 · Stabilized<br/>0.08088"]
    D --> E["Phase 5 · Targeted refinement<br/>0.07771"]
    style A fill:#172844,color:#fff,stroke:#7d8af2
    style B fill:#172844,color:#fff,stroke:#7d8af2
    style C fill:#302450,color:#fff,stroke:#ae8bff
    style D fill:#302450,color:#fff,stroke:#ae8bff
    style E fill:#0e474b,color:#fff,stroke:#42d9d1
```

## Research methodology

1. **Data:** 20,000 aligned CelebA faces at 128 × 128; identity-disjoint training (14k), validation (3k) and testing (3k).
2. **Corruption:** Rectangular and irregular masks; 1 denotes missing pixels, 0 denotes visible pixels.
3. **Input:** Three damaged normalized RGB channels plus one mask channel.
4. **Models:** Custom CNN, autoencoder, U-Net, VAE, conditional GAN, and progressive optimized/enhanced/stabilized/refined variants.
5. **Output:** Predicted RGB is composited *only* within missing regions.
6. **Evaluation:** Masked MAE, masked PSNR, masked SSIM and visual review. Pixel metrics alone cannot verify realism.

## Repository and code

```text
ReconstructAI-Image-Inpainting/
├── assets/
│   ├── banner.svg
│   ├── model_dashboard.svg
│   └── pipeline.svg
├── src/
│   ├── inference.py       # 4-channel preprocessing + compositing
│   └── masks.py           # deterministic rectangle masks
├── tests/
│   ├── test_inference.py  # inference contract tests
│   └── test_masks.py      # binary mask reproducibility and coverage checks
├── examples/
│   └── README.md          # gallery publication policy
├── docs/
│   ├── ARCHITECTURES.md
│   ├── NOTEBOOK_SOURCE_MAP.md
│   ├── EXPERIMENT_LOG.md
│   ├── QUALITY_DIAGNOSTIC.md
│   ├── LIMITATIONS_AND_REVIEW.md
│   └── REPRODUCIBILITY.md
├── requirements.txt
└── README.md
```

### Clone and test the inference utilities

```bash
git clone https://github.com/Nikhil306-ctrl/ReconstructAI-Image-Inpainting.git
cd ReconstructAI-Image-Inpainting
python -m pip install -r requirements.txt
python -m pytest -q
```

The reusable `src.inference.reconstruct(model, image, mask, device)` function accepts a **compatible loaded PyTorch generator** and returns native 128 × 128 output plus a full-resolution composite that retains all visible original pixels.

**The full trained model architecture definitions, checkpoint loader and complete training notebook are not yet integrated.** The inference contract tests use a synthetic generator; separate mask tests check seeded reproducibility, binary values, coverage tolerance and input validation. Neither suite tests reconstruction quality. The repository is not yet a one-command trained-model deployment.

## Explore the research

| Visuals | Experiments | Implementation |
|---|---|---|
| [Architecture diagrams](docs/ARCHITECTURES.md) | [Full comparison](#results) | [Notebook source map](docs/NOTEBOOK_SOURCE_MAP.md) |
| [Gallery provenance](examples/GALLERY.md) | [Experiment log](docs/EXPERIMENT_LOG.md) | [Reproducibility](docs/REPRODUCIBILITY.md) |

## Documentation

| Resource | What it contains |
|---|---|
| [Architecture diagrams](docs/ARCHITECTURES.md) | Pipeline, autoencoder, U-Net and conditional GAN |
| [Notebook source map](docs/NOTEBOOK_SOURCE_MAP.md) | Maps actual Colab code cells to models and evaluation |
| [Experiment log](docs/EXPERIMENT_LOG.md) | Model evolution and quantitative results |
| [Quality diagnostic](docs/QUALITY_DIAGNOSTIC.md) | 480-case region/mask study |
| [Reproducibility](docs/REPRODUCIBILITY.md) | Dataset, tensor contract, evaluation protocols |
| [Limitations and faculty review](docs/LIMITATIONS_AND_REVIEW.md) | Known failures and next steps |

## Limitations

- The model operates at **128 × 128**; resizing generated content does not recover high-frequency detail.
- Real uploaded images can differ substantially from the aligned training portraits.
- Hair, facial features, glasses, skin texture and complex backgrounds can be distorted or blurred.
- Synthetic masks are not a complete substitute for arbitrary user brush strokes.
- Inpainting creates plausible content; it cannot guarantee recovery of the true missing content.
- The README gallery contains selected notebook-derived portrait outputs; the official [CelebA research-use and redistribution terms](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html) require reviewing permission before publishing or reusing source-image portions. The raw CelebA dataset, private uploads and model checkpoints are not redistributed.

---

<div align="center"><sub>Academic deep-learning research · ReconstructAI · PyTorch</sub></div>
