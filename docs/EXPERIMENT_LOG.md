# ReconstructAI — Experimental evolution

This log separates the **baseline study**, successive **GAN refinement phases**, and the **deployment diagnostic**. All quantitative results below are recorded from the project experiments; different evaluation protocols must not be conflated.

## Dataset and experimental controls
- CelebA aligned face subset: 20,000 images, 128 × 128 RGB.
- Train / validation / test: 14,000 / 3,000 / 3,000, using official identity-disjoint partitions.
- Models trained from scratch; no pretrained generator or third-party inference API.
- Four-channel input: damaged RGB (missing pixels set to normalized zero) plus a binary mask.
- The compositing operation preserves unmasked pixels in the model-resolution output.

## Baselines
Five independent architecture families were trained: custom CNN, convolutional autoencoder, U-Net, VAE, and conditional GAN. Baseline evaluation used 3,000 test images × 6 mask conditions × 5 models = 90,000 model-image-mask evaluations. This original study is distinct from the later 400-image comparison.

## Optimization and refinement
| Stage | Change | Validation masked MAE | Validation SSIM |
|---|---|---:|---:|
| Baseline conditional GAN | U-Net generator and patch discriminator | 0.101399 | 0.472223 |
| Optimized GAN | SSIM- and edge-aware objectives | 0.096429 | 0.496677 |
| Enhanced GAN (Phase 3) | Gated convolutions, dilated residual processing, simplified masked attention, global/local discrimination, feature matching | 0.091256 | 0.537361 |
| Stabilized GAN (Phase 4) | Additional stabilization | 0.083471 | 0.557425 |
| Targeted refinement GAN (Phase 5) | Region-aware masking, texture and boundary objectives | 0.080273 | 0.573357 |

The Phase 4 best-epoch checkpoint was corrupted; the verified epoch-10 generator/discriminator pair was used instead. The Phase 5 selected checkpoint was verified after saving. These details matter for reproducibility.

## Final comparative subset
A separate comparison evaluated **10 experimental variants** across **6 architecture families** on **400 test images × 6 masks = 24,000 reconstructions**. Reported scores are masked-region metrics, not full-image photorealism scores.

| Variant | Masked MAE ↓ | PSNR ↑ | SSIM ↑ |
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
| Targeted refinement GAN | **0.07771** | **18.95** | **0.5855** |

**Interpretation:** Phase 5 has the best aggregate scores on this subset, but individual outputs may be blurry, inaccurate, or distorted. The original test set was consulted during development; therefore later test-subset comparisons should be described as exploratory rather than an untouched final generalization estimate.

## Hair-focused audit
200 validation images × 5 approximate hair masks × 3 GAN phases = 3,000 evaluations. Phase 5 achieved masked MAE 0.06642, PSNR 20.45 dB, SSIM 0.6129, and texture error 0.02222. The approximate masks may include skin or background; this does not establish hair-strand realism.

## Coverage and interface study
Validation-based coverage curves show decreasing reconstruction quality with larger missing regions. Suggested interface defaults (20% rectangular, 30% irregular) are provisional UI choices, **not validated safety or realism guarantees**.

## Open diagnostic
The first Gradio demonstration successfully executed inference but produced blurry and distorted reconstructions, including outside the eye region. A controlled validation-image comparison found near-identical outputs between the training-style inference function and the app's direct inference function (mean masked pixel difference approximately 0.32/255). This does **not** validate the Gradio brush-to-mask path, external-image generalization, or perceptual quality.

A comprehensive region/mask diagnostic is pending review. Do not advertise the demo as visually validated until that review is complete.
