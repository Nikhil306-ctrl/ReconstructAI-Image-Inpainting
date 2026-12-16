# Multi-region reconstruction diagnostic — 17 December 2026

## Scope
The latest Colab notebook completed a controlled diagnostic on **16 aligned CelebA validation images**, **10 mask scenarios**, and **3 GAN phases** (Enhanced, Stabilized, Targeted Refinement), totaling **480 reconstructions**. The same image and mask were used across the models.

The mask scenarios covered background, hair, eyes, nose, mouth, lower face, and training-versus-website rectangle/irregular masks at nominal 15% coverage.

## Recorded result
- **Phase 5** produced lower masked MAE than Phase 4 in **77.5%** of the image/mask pairs.
- **Phase 4** produced lower masked MAE in **22.5%**.
- Runtime was approximately **0.56 minutes** in the Colab environment.
- No training was performed and checkpoints were unchanged.

## Interpretation
Phase 5 is better on average in this sample, but the diagnostic does **not** demonstrate acceptable visual fidelity across all regions. The notebook generated four visual galleries and per-scenario metrics, which require perceptual review. In particular, a model may lower pixel error while still producing blurry or semantically incorrect content.

The separate Cell 14 validation test found mean masked pixel difference **0.3204/255** and maximum difference **2/255** between direct training-style and app inference. This checks direct inference parity on one image/mask, **not** the Gradio editor end-to-end path.

## Deployment decision
**Not approved for a quality-assured demo.** Validate the visual galleries, mask handling, face alignment, and preservation of original-resolution pixels outside the mask before publishing a final app.

The underlying validation images and generated galleries are not redistributed in this repository.
