# Limitations, review readiness, and next steps

## Established limitations
1. **128 × 128 native generation.** Upscaling cannot restore missing high-frequency detail. Preserve original-resolution pixels outside the mask in the app.
2. **Plausible synthesis is not recovery of ground truth.** Hidden eyes, expressions, hair, glasses and identity-specific features can be wrong.
3. **Domain gap.** The training/evaluation distribution is aligned CelebA portraits; uploaded images can differ in crop, lighting, camera, expression and background.
4. **Synthetic masks.** Rectangular and irregular masks do not fully represent real damage or arbitrary brush strokes.
5. **Region-specific uncertainty.** Eyes, mouth, hair and boundaries received additional attention. Glasses/frames, neck, skin texture, accessories and complex backgrounds have not received equivalent targeted optimization and validation.
6. **Metric limitations.** Masked MAE, PSNR and SSIM quantify pixel/structure agreement, not realism or identity preservation.
7. **Evaluation reuse.** Development considered previous test results. Avoid describing later subset analysis as a pristine unseen benchmark.
8. **Web demo not accepted.** Inference executes, but user testing exposed low-quality outputs. The direct pipeline parity check does not rule out brush conversion, crop/alignment, or domain generalization problems.

## Faculty review presentation
Show the five baseline architectures, explain the conditional GAN progression and report both successes and failure cases. Use actual output galleries and state which masks/images they represent. Do not claim successful reconstruction of every region.

## Pending work after feedback
- Complete multi-region and training-mask-versus-website-mask diagnostics.
- Verify the Gradio editor layer-to-mask conversion and native-resolution compositing end-to-end.
- Check face alignment/crop preprocessing and test on diverse consented portraits.
- If justified, explore higher-resolution, region-specific or identity-aware methods, with a fresh evaluation split.
- Publish a reproducible runnable demo only after acceptance tests.
- Obtain actual plagiarism/AI-detection reports through an institution-approved service; do not fabricate results.

## Data and privacy
CelebA images and pretrained/trained weight files are not distributed by default. Respect dataset licensing, portrait privacy, and consent. A public Gradio share link is temporary and should not be used with private images.
