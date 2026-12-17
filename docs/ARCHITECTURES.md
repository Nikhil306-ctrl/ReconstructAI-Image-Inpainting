# Architecture and reconstruction pipeline

The diagrams below document the actual **four-channel inpainting contract** used in the Colab experiments. They are conceptual architecture diagrams, not claims about exact kernel sizes or feature counts; the original notebook is the authority for those.

## End-to-end inference

```mermaid
flowchart LR
    A["Aligned RGB image<br/>128 × 128"] --> B["Apply binary mask<br/>1 = missing"]
    B --> C["Damaged RGB + mask<br/>4 input channels"]
    C --> D["Generator<br/>predicts RGB"]
    D --> E["Composite predicted pixels<br/>only where mask = 1"]
    A --> E
    E --> F["Reconstructed image"]
    style A fill:#132c47,color:#fff,stroke:#46d5e7
    style D fill:#3a2861,color:#fff,stroke:#b58aff
    style F fill:#153c42,color:#fff,stroke:#46d5e7
```

## Convolutional autoencoder

```mermaid
flowchart LR
    A["Masked RGB + mask"] --> B["Convolutional encoder"]
    B --> C["Compressed representation"]
    C --> D["Convolutional decoder"]
    D --> E["RGB prediction"]
    E --> F["Mask-only composite"]
    style C fill:#3a2861,color:#fff,stroke:#b58aff
```

An encoder compresses image context; a decoder predicts the missing region. Spatial detail may be lost during downsampling.

## U-Net

```mermaid
flowchart LR
    A["4-channel input"] --> B["Encoder level 1"]
    B --> C["Encoder level 2"]
    C --> D["Bottleneck"]
    D --> E["Decoder level 2"]
    E --> F["Decoder level 1"]
    F --> G["RGB output"]
    B -. "skip connection" .-> F
    C -. "skip connection" .-> E
    style D fill:#3a2861,color:#fff,stroke:#b58aff
```

Skip connections pass spatial features from encoder to decoder. Diagram is illustrative of U-Net topology, not a layer-by-layer reproduction.

## Conditional GAN

```mermaid
flowchart LR
    X["Damaged RGB + mask"] --> G["Generator"]
    G --> P["Predicted RGB"]
    P --> C["Mask-only composite"]
    O["Original image"] --> R["Real target"]
    C --> D["Discriminator"]
    R --> D
    D --> L["Adversarial signal"]
    C --> Q["Reconstruction / region losses"]
    L -. "training feedback" .-> G
    Q -. "training feedback" .-> G
    style G fill:#3a2861,color:#fff,stroke:#b58aff
    style D fill:#132c47,color:#fff,stroke:#46d5e7
```

The discriminator is used during adversarial training; reconstruction inference uses the generator. The refined GAN variants change training and model components across phases.

## GAN progression — matched final comparison

| Variant | Masked MAE ↓ | Change vs baseline GAN |
|---|---:|---:|
| Baseline conditional GAN | 0.09852 | reference |
| Optimized GAN | 0.09364 | −4.95% |
| Enhanced GAN / Phase 3 | 0.08837 | −10.30% |
| Stabilized GAN / Phase 4 | 0.08088 | −17.90% |
| Targeted refinement / Phase 5 | **0.07771** | **−21.12%** |

The final 400-image × 6-mask × 10-model comparison is exploratory; metric improvements do **not** guarantee perceptually faithful results for every masked face.

### Visual-evidence policy

Only genuine saved outputs from the executed notebook should appear in the reconstruction gallery. Do not substitute synthetic portraits or unverified example images. A gallery must use the same source image and mask when comparing architectures. The web demo is intentionally excluded until validated.
