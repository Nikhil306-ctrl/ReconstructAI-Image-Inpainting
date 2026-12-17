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

A comparative deep-learning research project investigating **image inpainting using convolutional autoencoders and conditional GANs**. Five model families were developed into ten experimental variants, with particular attention to reconstructing masked regions while preserving observed pixels.

![Reconstruction pipeline](assets/pipeline.svg)

### Reconstruction gallery · actual notebook outputs

**Original → Masked input → Phase 5 reconstruction** is the primary visual comparison. A six-example mixed-region gallery has been prepared from the executed notebook, covering **eyes, mouth, cheek, hair, irregular eye masks and jaw**.

The gallery image is **not yet hosted in this repository**. It must be uploaded as `examples/real_reconstructions.jpg` before embedding it publicly. No synthetic portraits or invented before/after images are substituted. See [gallery provenance and upload checklist](examples/GALLERY.md).

<!-- Once the reviewed genuine image has been uploaded, replace this comment with:
![Six genuine ReconstructAI before/masked/reconstructed comparisons](examples/real_reconstructions.jpg)
-->

### Research at a glance

| Dataset | Experiments | Evaluation | Best masked MAE |
|:--:|:--:|:--:|:--:|
| **20,000** aligned CelebA images | **10** variants | **24,000** final-subset reconstructions | **0.07771** |

> **Current limitation:** The prototype web application runs inference, but blurry and distorted results on user-uploaded images have **not** passed visual acceptance testing. Stronger average metrics do not mean all reconstructions look realistic.

## Results

![Model comparison dashboard — all ten variants](assets/model_dashboard.svg)

Final comparative subset: **400 test images × 6 mask conditions × 10 variants**. Lower MAE is better. This subset is exploratory because test results were consulted during development.

| Architecture / variant | Masked MAE ↓ | PSNR (dB) ↑ | SSIM ↑ |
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
6. **Evaluation:** Masked MAE, PSNR, SSIM and visual review. Pixel metrics alone cannot verify realism.

## Repository and code

```text
ReconstructAI-Image-Inpainting/
├── docs/ARCHITECTURES.md  # architecture diagrams and progression\n├── assets/
│   ├── banner.svg
│   ├── model_dashboard.svg
│   └── pipeline.svg
├── src/
│   ├── inference.py       # 4-channel preprocessing + compositing
│   └── masks.py           # deterministic rectangle masks
├── tests/
│   └── test_inference.py  # inference contract tests
├── examples/
│   └── README.md          # gallery publication policy
├── docs/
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

**The full trained model architecture definitions, checkpoint loader and complete training notebook are not yet integrated.** The utility tests use a synthetic generator for correctness checks; they do not test reconstruction quality. The repository is not yet a one-command trained-model deployment.

## Explore the research

| Visuals | Experiments | Implementation |
|---|---|---|
| [Architecture diagrams](docs/ARCHITECTURES.md) | [Full comparison](#results) | [Notebook source map](docs/NOTEBOOK_SOURCE_MAP.md) |
| [Gallery provenance](examples/GALLERY.md) | [Experiment log](docs/EXPERIMENT_LOG.md) | [Reproducibility](docs/REPRODUCIBILITY.md) |

## Documentation

| Resource | What it contains |
|---|---|
| [Architecture diagrams](docs/ARCHITECTURES.md) | Pipeline, autoencoder, U-Net and conditional GAN |\n| [Notebook source map](docs/NOTEBOOK_SOURCE_MAP.md) | Maps actual Colab code cells to models and evaluation |\n| [Experiment log](docs/EXPERIMENT_LOG.md) | Model evolution and quantitative results |
| [Quality diagnostic](docs/QUALITY_DIAGNOSTIC.md) | 480-case region/mask study |
| [Reproducibility](docs/REPRODUCIBILITY.md) | Dataset, tensor contract, evaluation protocols |
| [Limitations and faculty review](docs/LIMITATIONS_AND_REVIEW.md) | Known failures and next steps |

## Limitations

- The model operates at **128 × 128**; resizing generated content does not recover high-frequency detail.
- Real uploaded images can differ substantially from the aligned training portraits.
- Hair, facial features, glasses, skin texture and complex backgrounds can be distorted or blurred.
- Synthetic masks are not a complete substitute for arbitrary user brush strokes.
- Inpainting creates plausible content; it cannot guarantee recovery of the true missing content.
- CelebA images, private uploads and model checkpoints are **not redistributed**.

---

<div align="center"><sub>Academic deep-learning research · ReconstructAI · PyTorch</sub></div>
