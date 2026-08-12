# visual-localization

Terrain matching and visual localization for UAVs in GNSS-denied
environments, built from first principles.

300 hours · 10 weeks.

The goal is to understand the full pipeline — `camera → features →
cross-domain matching → RANSAC → homography/PnP → pose` and
`PyTorch → ONNX → TensorRT → INT8 → edge` — well enough to draw it on a
whiteboard and defend every box: what problem it solves, why it exists,
how it fails, and what it trades off.

## The golden rule

**Paper first, code second.** If I write `cv2.findHomography` before
solving a DLT by hand via SVD, the week doesn't count.

Each day's code is **verification**, not discovery.

## Daily structure (4 h)

Alongside contract work, so 4 h/day rather than 6. The syllabus stretches
to roughly 15 weeks instead of 10 — that's what actually fits.

| Block | Time | Notes |
|---|---|---|
| C++ | 45 min | First thing, before contract work |
| **Paper** | **1.5 h** | The core. Not negotiable |
| Code | 1 h | Verification in Python |
| Recall | 45 min | Out loud, in English, no notes |

Paper and recall absorb no cuts. The Python code block does — in
derivation weeks it's twenty lines confirming what was just derived by
hand.

## Roadmap

| Weeks | Block |
|---|---|
| 1-3 | Linear algebra: transformations, SVD, least squares |
| 4-5 | Deep learning fundamentals and CNNs · C++ blocks 1-2 |
| 6-7 | Projective geometry: homographies, DLT, RANSAC, PnP |
| 8 | Learned features and cross-domain matching |
| 9 | ONNX, TensorRT, quantization, edge deployment · C++ block 3 |
| 10 | End-to-end capstone and benchmark |

## C++ track

45 min × 3 days/week from week 1 — mechanics only, so that the main C++
blocks in weeks 4-5-9 land on a working toolchain instead of a cold start.

Taken from the code block. Never from paper or recall.

See [`cpp-track/`](cpp-track/).

## Context track

Running in parallel from week 1: the classical pipeline as a black box.
It works on ordinary photo pairs and **fails** on aerial ones.
Documenting *how* it fails is the point — it's the question the rest of
the course answers.

See [`context-track/`](context-track/).

Rule: **I may use the black box, I may not claim to understand it.**

## Progress

| Day | Topic | Status |
|---|---|---|
| 01 | Vectors, span, basis, the matrix as a transformation | In progress |

## Layout

```
dayNN/
├── day-NN-*.md      notes for the day
└── dayNN_*.py       numerical verification
```

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install numpy matplotlib
python day01/day01_transformations.py
```
