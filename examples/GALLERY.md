# Real reconstruction gallery — publication checklist

The gallery must use genuine outputs extracted from the executed ReconstructAI Colab notebook.

## Approved visual structure

Six mixed-region examples, each with three columns:

| Original | Masked input | Phase 5 reconstruction |
|---|---|---|
| Same source image | Same image, applied mask | Same input, model prediction composited into missing region |

Suggested region coverage: eyes/eyebrows, mouth/lower face, cheek, hair/forehead, irregular eye mask, jaw.

## Provenance

- Original source: executed Colab notebook, **not** an image generator.
- Model: Phase 5 targeted refinement GAN, verified epoch-7 checkpoint.
- Model input: 128×128 aligned RGB + binary mask.
- Images may look imperfect; do not retouch results to improve perceived accuracy.
- Reuse the same image and mask for fair cross-model comparisons.
- Do not claim an image is from the notebook without checking its extraction.
- Check CelebA redistribution permissions and any personal-photo consent before publishing images to a public repository.

## Integration

1. Review the genuine exported gallery and image-use rights.
2. Add the approved file as `examples/real_reconstructions.jpg` to GitHub.
3. Replace the HTML comment in the README gallery section with the provided Markdown image line.
4. Verify the image renders correctly on GitHub desktop and mobile.

**Current state:** The gallery has been prepared outside the repository but the binary asset has not been committed. Do not label the GitHub gallery complete until the image renders.
