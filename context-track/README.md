# Context track

2 hours every Friday, weeks 1-5. Taken from the input block.

**This does not replace the derivation: it precedes it as exposure.**
See first, reproduce later.

## Why it exists

To reach week 7 having already watched the thing I'm about to derive
fail. The derivation then lands on a question I already asked myself,
instead of on a blank page.

It's also the capstone in embryo. Each block of the course replaces one
piece from the inside:

| Week | What gets replaced |
|---|---|
| 4 | SuperPoint replaces SIFT |
| 7 | My own DLT replaces `cv2.findHomography` |
| 9 | TensorRT replaces PyTorch |
| 10 | Integration and polish — not building from scratch |

## The rule

**I may use the black box. I may not claim to understand it.**

The day I derive the DLT, I go back to the week 1 script and rewrite it
without OpenCV.

## Plan

| Week | Task | Status |
|---|---|---|
| 1 | Classical OpenCV pipeline as a black box: SIFT → match → RANSAC → homography, on two photos of the same place. Make it work. Without understanding why. Good | Pending |
| 2 | Repeat on an aerial / satellite orthophoto pair. **It fails.** Record exactly *how*: fewer keypoints, scattered matches, absurd homography | Pending |
| 3 | Read the SuperPoint paper end to end. I won't understand it. **Write down the 5 things I don't understand** — those are the week 8 objectives | Pending |
| 4 | Run pretrained SuperPoint on the pair that failed in week 2. Compare | Pending |
| 5 | Export a model to ONNX and run it. Break it on purpose. Read the error | Pending |

## What has to end up written down

The interesting part isn't the script — it's the comparison. By the end
of week 2 the "works here / breaks there" pair must be documented with
numbers: keypoints detected, matches, RANSAC inliers, and the resulting
homography.

That contrast is the answer to the central question of this project:
**why does classical matching fail cross-domain?**

## Note on the list of unknowns

The list of 5 unknowns from week 3, dated and then resolved in week 8,
is the best record of learning in this repo. Don't delete it when it's
resolved — strike it through.
