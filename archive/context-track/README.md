# Context track

The classical pipeline as a black box, and how it fails.

**Schedule:** [`PLAN.md`](../PLAN.md). One session per week, taken from
the input block, W01–W05.

**This does not replace the derivation: it precedes it as exposure.**
See first, reproduce later.

## Why it exists

To reach W07 having already watched the thing I'm about to derive fail.
The derivation then lands on a question I already asked myself, instead
of on a blank page.

It's also the capstone in embryo. Each block of the course replaces one
piece from the inside:

| When | What gets replaced |
|---|---|
| W10 | SuperPoint replaces SIFT |
| W07 | My own DLT replaces `cv2.findHomography` |
| W11 | TensorRT replaces PyTorch |
| W12 | Integration and polish — not building from scratch |

## The rule

**I may use the black box. I may not claim to understand it.**

The day I derive the DLT, I go back to the W01 script and rewrite it
without OpenCV.

## Sessions

| Week | Task | Status |
|---|---|---|
| W01 | Classical OpenCV pipeline as a black box: SIFT → match → RANSAC → homography, on two photos of the same place. Make it work. Without understanding why. Good | Pending |
| W02 | Repeat on an aerial / satellite orthophoto pair. **It fails.** Record exactly *how*: fewer keypoints, scattered matches, absurd homography | Pending |
| W03 | Read the SuperPoint paper end to end. I won't understand it. **Write down the 5 things I don't understand** — those are the W10 objectives | Pending |
| W04 | Run pretrained SuperPoint on the pair that failed in W02. Compare | Pending |
| W05 | Export a model to ONNX and run it. Break it on purpose. Read the error | Pending |

## What has to end up written down

The interesting part isn't the script — it's the comparison. By the end
of W02 the "works here / breaks there" pair must be documented with
numbers: keypoints detected, matches, RANSAC inliers, and the resulting
homography.

That contrast is the answer to the central question of this project:
**why does classical matching fail cross-domain?**

## Note on the list of unknowns

The list of 5 unknowns from W03, dated and then resolved in W10, is the
best record of learning in this repo. Don't delete it when it's resolved
— strike it through.
