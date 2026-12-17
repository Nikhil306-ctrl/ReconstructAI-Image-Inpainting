# Notebook-to-source map (verified against uploaded Colab notebook)

The executed source notebook has 17 code cells (0–16). **It is a stateful Colab research workflow, not a standalone application.**

| Cell | Actual implementation |
|---|---|
| 0–1 | Drive mounting, dataset setup and run configuration |
| 2 | `InpaintingDataset`, `generate_mask`, `CustomCNN`, `Autoencoder`, `UNet`, `VAE`, `PatchDiscriminator`, `build_model`, `train_model`, checkpoint saving and validation |
| 4 | Checkpoint resumption |
| 5–6 | Comparative testing and reconstruction-quality diagnostics |
| 7 | Phase 3 enhanced GAN: `GatedConv`, `GatedResidual`, `MaskedContextAttention`, `EnhancedGenerator`, `EnhancedDiscriminator` |
| 8–10 | Phase 4 stabilization, checkpoint diagnosis and recovery |
| 11 | Quality diagnostics |
| 12–13 | Runtime restoration / uploaded helper |
| 14 | Phase 5 targeted refinement: `TargetedRefinementDataset`, texture and boundary losses, checkpoint verification |
| 15 | Focused hair-region evaluation |
| 16 | Final comparison and metrics: `final_load_model`, `final_mask`, `final_metrics` |

## Verified evaluation

- 20,000 aligned CelebA images; identity-disjoint 14,000 / 3,000 / 3,000 split.
- 10 evaluated variants; 400 test images × 6 mask scenarios × 10 models = 24,000 evaluations.
- Final Phase 5 masked MAE: **0.0777098**; PSNR **18.94786 dB**; SSIM **0.5854891**.
- Phase 4 used verified epoch-10 checkpoint after a corrupted best-checkpoint artifact. Phase 5 best checkpoint: epoch 7.

## Repository release gates

- [ ] Add the actual output-stripped notebook and its source exports.
- [ ] Document runtime-restoration helper and Drive checkpoint layout.
- [ ] Test a clean Colab runtime before claiming reproducibility.
- [ ] Keep the private dataset, raw portraits and checkpoints out of the public repository.

The training notebook source is the authoritative implementation. Standalone `src/` helpers are **not** replacements for the original trained architecture unless explicitly verified.
