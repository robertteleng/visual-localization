# PLAN

The schedule. This is the only file that says *when*. Everything else says
*what*.

## Naming

| Scale | Range | Meaning |
|---|---|---|
| `D` | D01–D72 | One day. The atomic unit |
| `W` | W01–W12 | One week = 6 days. Sunday off |
| `L` | L1, L2, L3 | One level = 4 weeks = 24 days |

Content keeps its own label and carries no calendar:

| Label | Range | Lives in |
|---|---|---|
| `Cap` | learncpp | [`cpp-track/`](cpp-track/) |
| `M` | M1–M12 | [`perception-track/`](perception-track/) |
| `S` | S1–S10 | `syllabus.md` |

Read it as: **on D14 I do the C++ chapter of the day and M2.**

> **S is a block, not a week.** `syllabus.md` and the older notes call
> these "semana 1…10"; they mean S1…S10. S7 is a *content block* that
> happens during W07 — the two sevens are a coincidence, not a rule. S1
> spans W01–W02; S6 and S7 share W07; S3 is split between W06 and W09.

## What this plan compresses

The syllabus alone is 300 h. Adding the perception track and C++ does not
fit in 72 days, so the syllabus is compressed by roughly a third. Where it
went:

| | Compression | How |
|---|---|---|
| S1, S2, S9, S10 | None | Kept whole |
| S6, S7 | Merged | Same content as M5, M4, M7, M8 — taught once, not twice |
| S3 | Split | 3.1–3.2 in W06 where M3 needs the Jacobian; 3.3–3.5 in W09 with S4 |
| S4, S5, S8 | **Real cut** | Roughly halved. This is the actual price of the perception track |

The cut lands on deep learning and cross-domain matching. That is the
right trade **if** the target is perception and estimation roles. If
terrain matching becomes the primary target, S4, S5 and S8 need their
hours back and L3 grows past W12.

## The day — 7.5 h, identical every day

| # | Block | Time |
|---|---|---|
| 1 | C++ | 1.5 h |
| 2 | Input — video and text | 1 h |
| 3 | **Paper — derive by hand** | 2.5 h |
| 4 | Code — verification and artifact | 1.5 h |
| 5 | **Recall — out loud, English, no notes** | 1 h |

Blocks 3 and 5 are not negotiable. Everything else flexes.

**Minimum viable day:** block 1 only. Ten minutes of C++ counts as a day
done. A day that needs seven perfect hours is a day that gets postponed.

**Daily check:** the code must reproduce, numerically, the exercises
solved on paper that morning. If they disagree, one of them is wrong and
the day does not close.

## The two rules

**Paper before code.** Don't write `cv2.findHomography` before solving a
DLT by hand. Code verifies; it does not discover.

**The AI does not write the C++.** Try it, watch it compile or fail,
*then* ask why. This is what keeps `aria-core` from happening twice.

Always: `-Wall -Wextra -fsanitize=address,undefined`

## Paper applies to C++ too

In maths you derive, then numpy verifies. In C++ you **predict**, then the
compiler and the sanitizer refute you. Same discipline, different shape.

Before compiling, by hand: **what I expect to happen, and why.**
After running: **what actually happened, and if I was wrong, why.**

The refutation is what teaches. Without a written prediction there is
nothing to refute — only a number on screen, forgotten by tomorrow. That
is exactly how the first attempt was lost: 21 lines of code, no notes,
the sanitizer never run.

Every C++ day commits a `notes.md` with those four things. **On C++ days
the notes are the deliverable, not the code.**

---

# L1 · D01–D24 · Foundations and the estimation spine

**Claim at the end:** estimation fundamentals defensible under
questioning, and C++ that is mine.
**Cannot claim:** VIO, or ownership of a production pipeline.

## W01 · D01–D06

| Day | C++ | Paper |
|---|---|---|
| D01 | Cap 0.11, 1.6 · warnings, undefined behavior | S1.1 · Vectors, span, basis, the matrix as a transformation |
| D02 | Cap 0, 1 · basics | S1.2 · Matrix product, inverse, determinant |
| D03 | Cap 2 · functions, files, the linker | S1.3 · Four subspaces, rank, null space |
| D04 | Cap 4 · fundamental types, sizeof | S1.4 · Orthogonality, projection, norms |
| D05 | Cap 4 · signed, unsigned, overflow | S1.5 · Least squares, pseudoinverse, `Ax = 0` |
| D06 | Cap 7 · scope, duration | M11 · Tracking, association, Hungarian |

**W01 done when:** I can say why least squares is a projection and why
`Ax = 0` is a different problem, and I compile and link two files by hand.

**Everything restarts from zero, by hand.** The existing `day01/` and
`cpp-track/day01/` stay as history and are not opened during W01 —
reading last month's polished notes is not the same as deriving it, and
neither of them was derived. That is the whole reason for the restart.

M12 moves to D07. Nothing depends on it.

M11 and M12 stay in W01 but move to the end. They are domain vocabulary,
they are cheap, and they do not block anything. **If the Sphere call
lands earlier in the week, swap them back to D01–D02** — that is the one
reason to reorder.

## W02 · D07–D12

| Day | C++ | Paper |
|---|---|---|
| D07 | Cap 8 · control flow | M12 · EO/IR, NUC, AGC, `λ̇` |
| D08 | Cap 5 · const, string | S1 · Saturday close-out, the 6 questions |
| D09 | Cap 12 · references and pointers | M1 · Gaussian, product of two |
| D10 | Cap 12 · pointers, nullptr | M1 · Kalman form, `K` |
| D11 | Cap 16, 17 · vector, C arrays | M1 · Prediction, process noise |
| D12 | Cap 17.7–17.9 · decay, pointer arithmetic | M1 · Exercises |

**W02 done when:** I derive the Kalman filter from Bayes without a single
matrix, and the sanitizer finds no leaks.

## W03 · D13–D18

| Day | C++ | Paper |
|---|---|---|
| D13 | Cap 20.2 · the stack and the heap | M2 · Covariance, off-diagonal |
| D14 | Cap 19 · new, delete | M2 · The five equations |
| D15 | Cap 14, 15 · classes, destructors, RAII | M2 · Constant velocity |
| D16 | Cap 22 · unique_ptr, shared_ptr, std::move | M2 · Observability |
| D17 | **Exit test · read `EkfFusion.cpp`** | M4 · RANSAC |
| D18 | Artifact · Joseph form | M4 · Iterations, threshold |

**W03 done when:** C++ phase 1 exit test passed, and the five equations on
a whiteboard from memory.

If the exit test fails, phase 1 extends and the artifact waits. That is
the measurement working, not the plan failing.

## W04 · D19–D24

| Day | C++ | Paper |
|---|---|---|
| D19 | Artifact · chi-squared gating | M4 · Mahalanobis, M-estimators |
| D20 | Artifact · Hungarian | M5 · Pinhole, homogeneous |
| D21 | Artifact · Track lifecycle | M5 · Distortion, back-projection |
| D22 | Artifact · Two-pass association | Integration |
| D23 | Artifact · End-to-end run | Integration |
| D24 | Artifact · Measure and document | **L1 review** |

**L1 done when:** a multi-object tracker in C++, written by hand, runs
end to end.

> **Decision gate D24.** In writing, that day: continue to L2, or stop and
> put everything into applications. Not before, not after.

---

# L2 · D25–D48 · Geometry and reclamation

**Claim at the end:** the full pipeline including VIO, and `aria-core`
reclaimed as mine.

C++ switches to phase 2: rewriting `aria-core` by hand, smallest module
first.

## W05 · D25–D30

| Day | C++ | Paper |
|---|---|---|
| D25–D30 | Phase 2 · module 1 | S2 · Decompositions, SVD |

**W05 done when:** SVD by hand on a small matrix, and the first
`aria-core` module is mine.

S2 is the critical node of the syllabus. It unlocks M7, M8 and M10.

## W06 · D31–D36

| Day | C++ | Paper |
|---|---|---|
| D31–D32 | Phase 2 · module 2 | S3.1–3.2 · Gradient, **Jacobian**, Hessian |
| D33–D34 | Phase 2 · module 2 | M3 · Least squares, Gauss-Newton, LM |
| D35–D36 | Phase 2 · module 2 | M6 · SO(3), exponential map, error-state |

**W06 done when:** Rodrigues by hand, and I can say in four sentences why
the ESKF filters the error and not the state.

**S3 comes first and it is not optional.** Gauss-Newton linearizes with a
Jacobian and M9 propagates covariance with one. Reaching M3 without S3.1–3.2
means copying a formula instead of deriving it.

The rest of S3 — gradient descent, learning rate, convexity — is not needed
here. It travels with S4 and S5 in W09, where it explains
`loss.backward()`.

## W07 · D37–D42

| Day | C++ | Paper |
|---|---|---|
| D37–D38 | Phase 2 · module 3 | S6 + M5 second pass · calibration |
| D39–D40 | Phase 2 · module 3 | S7 + M7 · Two-view, essential matrix |
| D41–D42 | Phase 2 · module 3 | M8 · Triangulation, PnP |

**W07 done when:** DLT by hand, and `cv2.findHomography` is replaced by my
own in the context track.

## W08 · D43–D48

| Day | C++ | Paper |
|---|---|---|
| D43–D48 | Phase 2 · `EkfFusion` | M9 · IMU, VIO, preintegration, frames |

**L2 done when:** `aria-core` is defensible because I rewrote it.

M9 is the densest module in the course and gets a full week. Do not start
it on a bad week.

> **Decision gate D48.** Continue to L3, or stop.

---

# L3 · D49–D72 · Differentiator and capstone

**Claim at the end:** the edge differentiator closed, and a capstone on
the Jetson with measured numbers.

## W09 · D49–D54

| Day | C++ | Paper |
|---|---|---|
| D49–D51 | STL, containers | S3.3–3.5 + S4 · Backprop, gradient descent, DL fundamentals |
| D52–D54 | Threads, mutex, atomics | S5 · CNNs |

**W09 done when:** I can draw a convolution and say what it costs.

Concurrency is what both job offers ask for.

## W10 · D55–D60

| Day | C++ | Paper |
|---|---|---|
| D55–D58 | `cv::Mat`, memory layout | S8 · Learned features, cross-domain |
| D59–D60 | `cv::Mat`, memory layout | M10 · Factor graphs, BA vs pose graph |

**W10 done when:** SuperPoint replaces SIFT, and the five unknowns written
down in W03 are struck through.

## W11 · D61–D66

| Day | C++ | Paper |
|---|---|---|
| D61–D66 | TensorRT from C++, pinned memory, streams | S9 · ONNX, TensorRT, INT8, Jetson |

**W11 done when:** the L1 tracker is quantized and running on the Jetson
Orin Nano, with FPS and latency measured before and after.

This week is the differentiator. It turns a past result into a present
capability, on code that is mine.

## W12 · D67–D72

| Day | Content |
|---|---|
| D67–D70 | S10 · End-to-end capstone and benchmark |
| D71–D72 | Mock interviews, out loud, in English |

**L3 done when** I can draw both pipelines on a whiteboard and defend
every box — what it solves, why it exists, how it fails, what it trades:

```
camera → features → cross-domain matching → RANSAC → homography/PnP → pose
PyTorch → ONNX → TensorRT → INT8 → edge
```

---

# Progress

| Level | Days | Status |
|---|---|---|
| L1 | D01–D24 | D01 done |
| L2 | D25–D48 | — |
| L3 | D49–D72 | — |

# Outside the plan

30 minutes a day for applications and narrative. The job search does not
pause for the course, and a level that ends with nothing sent is a level
half wasted.
