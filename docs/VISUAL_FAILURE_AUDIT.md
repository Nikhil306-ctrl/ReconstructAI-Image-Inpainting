# Visual failure audit — Cell 15

Source: uploaded executed notebook `ReconstructAI_Training_(9) (5)(1).ipynb`, Cell 15. Four visual galleries, 16 validation images × 10 mask scenarios × 3 model phases = 480 reconstructions.

## What the galleries show

- **Eyes/forehead:** Outputs are recognizable but eye shape, eyebrows, and fine texture can change.
- **Mouth/lower face:** Most visibly concerning. Smile, lips, teeth, mustache, and chin geometry can change. These are not just resolution artifacts.
- **Hair:** Broad structure survives, but strands and fine texture are smoothed; sometimes hairline and bangs are synthesized incorrectly.
- **Large / irregular masks:** Reconstruction becomes less faithful as missing context increases; the generator invents plausible facial structure.
- **Model phases:** Phase 5 is usually less distorted than Phase 3, but all phases have perceptual failures. In the notebook's paired metric comparison, Phase 5 beats Phase 4 on masked MAE in 77.5% of cases. This is not a perceptual-quality score.

## Mask distribution mismatch

The notebook's mask visualization shows that a training rectangle at 15% coverage and a website rectangle at 15% coverage are placed differently. The website irregular mask contains small disconnected interior holes absent from the corresponding training example. Identical coverage is **not** equivalent to identical geometry or difficulty.

Recorded Phase 5 masked MAE: training rectangle 15% **0.0599**, website rectangle 15% **0.0805** (~34% higher). This is an association in a small diagnostic, not proof of causality.

## Evidence on inference

Cell 14 compares the same image and eye mask through training and website inference, yielding mean masked difference ~0.3204 / 255 and maximum 2 / 255. Thus the direct model inference path is approximately consistent on that case. **Gradio brush-to-mask conversion and out-of-distribution uploaded portraits remain untested.**

Cell 13's post-launch patch preserves original-resolution pixels outside the mask, but this does not restore details *inside* the generated 128×128 patch.

## Priority fixes

1. **Fix mask preprocessing first:** enforce binary masks after resize; remove tiny disconnected holes and accidental speckles; keep brush masks aligned with the original image. Show a mask overlay and coverage percentage in the UI. Do not silently alter deliberate small strokes.
2. **Expose a training-style rectangle mode** and compare the same image, location and coverage against website masks. This separates geometry effects from inference effects.
3. **Preserve original pixels outside the mask** at native resolution, and use a narrow, optional feather band at the mask boundary to reduce seams. Never blur the entire image.
4. **Add explicit model warnings:** 128×128 training portraits; complex faces, mouths, glasses and large masks can look incorrect. Do not market Phase 5 as photorealistic.
5. **Only after matched-mask testing:** consider training augmentation on the actual user mask distribution and improving the generator/losses. Track held-out perceptual review alongside MAE/PSNR/SSIM.

## Acceptance tests before calling the demo ready

- Unmasked output pixels match the uploaded original exactly (unless explicitly opted into edge blending).
- Identical image/mask tensors give matching notebook and app model outputs within numerical tolerance.
- Masks rendered in the browser and masks fed to the generator agree at the model's 128×128 resolution.
- Manual review of at least eyes, mouth, hair, glasses, irregular shapes, and large masks; include failures, not just best cases.
- No claims that missing content is recovered ground truth.

**Status:** diagnostic inspected; no retraining, checkpoint modification or live Gradio fix is claimed here.
