# Perception track

Estimation, sensor fusion and tracking. What `syllabus.md` does not cover.

**Content:** M1 to M12, below.
**Schedule:** [`PLAN.md`](../PLAN.md).

## Why this track exists

The main syllabus is built around terrain matching and visual
localization: linear algebra, projective geometry, learned features,
edge deployment. It contains **two mentions of the IMU and zero of
Kalman, tracking, EKF, quaternions, SLAM or VIO**.

That is not an oversight — it is a different axis of the same job. Every
UAV autonomy role asks for both. This track adds the missing axis without
duplicating a single hour of the syllabus.

Source material: `PRIVATE/curso-percepcion-estimacion.md`.

## What is already covered — do not study twice

| Module | Already covered by | Read as second pass on |
|---|---|---|
| M4 · RANSAC | S7 | D17–D19 |
| M5 · Camera model, distortion | S6 | D20–D21, D37–D38 |
| M3 · Least squares, Gauss-Newton, LM | S1–S3 | D33–D34 |
| M7 · Two-view geometry, essential matrix | S7 | D39–D40 |
| M8 · Triangulation, PnP | S7 | D41–D42 |

On the second pass take only what the syllabus lacks: for M4, the
**Mahalanobis gating** inside the filter; for M5, the **thermal and
wide-FOV** models.

## What is missing — this is the track

| Module | Content | Days | Depends on |
|---|---|---|---|
| **M11** | Multi-object tracking, data association, tiny objects | D01–D02 | M2, M4 |
| **M12** | EO/IR, NUC, AGC, proportional navigation | D03 | M5 |
| **M1** | The Gaussian and the 1D Kalman filter | D09–D12 | — |
| **M2** | Covariance, the five matrix equations, observability | D13–D16 | M1 |
| **M6** | Rotations, SO(3), exponential map, error-state | D35–D36 | — |
| **M9** | IMU, VIO, preintegration, reference frames, latency | D43–D48 | M2, M6 |
| **M10** | Factor graphs, BA vs pose graph, Schur, marginalization | D59–D60 | M3, M9 |

M11 and M12 come **first**, out of dependency order, on purpose: they are
the domain vocabulary and they are cheap. Read them as exposure, then
return once M2 and M4 are solid.

M9 gets a full week. It is the densest module in the course and needs M2
and M6 solid — do not start it on a bad week.

**M3 and M9 depend on S3.** Gauss-Newton linearizes with a Jacobian and
M9 propagates covariance with one. S3.1–3.2 sits at D31–D32 for exactly
that reason. Do not skip it to reach the module faster.

## The artifact · D17–D24

The L1 modules converge on **one** deliverable, not seven exercises:

> A multi-object tracker in C++ — constant-velocity Kalman filter,
> chi-squared gating, Hungarian assignment, two-pass association,
> track lifecycle — written by hand, ported to the Jetson Orin Nano and
> benchmarked.

Twelve toy files are looked at by nobody. One tracker that runs on real
hardware with measured numbers is simultaneously proof of C++, proof of
edge work and proof of domain.

The detector is not trained: an existing YOLO in ONNX. The work is the
tracker.

**Prerequisite:** this artifact cannot start before the C++ exit test on
D16. Writing a Kalman filter in Eigen while still learning what the linker
does produces code that compiles and teaches nothing — the `aria-core`
failure mode again. Foundations first, then the artifact.

## Rules

Same as the rest of the repo. Paper before code. The code of the day
reproduces the exercises solved by hand that morning. The AI does not
write the C++.

## Exit test · D24 and D48

Without notes, drawing on a whiteboard, out loud, in English:

- [ ] Why precisions add, and what `K` means
- [ ] What the off-diagonal terms of `P` mean, and why velocity is observable from position alone
- [ ] Why a single outlier destroys least squares
- [ ] Why Mahalanobis beats IoU for small fast targets
- [ ] Why mAP is the wrong metric for C-UAS
- [ ] Why rotations need a tangent space, and why the ESKF filters the error
- [ ] Why the IMU is a process model and not a measurement
- [ ] The exact difference between pose graph and bundle adjustment
- [ ] What terminal guidance actually needs from a perception system
