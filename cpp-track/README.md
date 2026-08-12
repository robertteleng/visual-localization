# C++ track

45 min/day, first thing — before contract work. Five days a week.

## Why first thing

Contract work consumes the best attention. C++ left for the evening
doesn't happen. 45 minutes at the start of the day is less than feels
necessary, and that's exactly why it survives six months.

## Hard rule: the AI does not write

Try it yourself. It compiles or it doesn't. *Then* ask why.

The moment the AI writes the C++, this reproduces the exact problem that
already exists in `aria-core` — 5,593 lines that compile, hit 80 FPS, and
can't be defended in an interview.

Always compile with:

```
-Wall -Wextra -fsanitize=address,undefined
```

The sanitizers teach memory management faster than any book, because they
say exactly what broke and where.

## Phase 1 — foundations (weeks 1-3, ~11 h)

No existing code yet. Reading `aria-core` without knowing what a
`unique_ptr` is teaches copying, not C++.

| Week | Content |
|---|---|
| 1 | Toolchain: compile one file by hand, no CMake — see what the compiler actually does. Then a minimal `CMakeLists.txt`. Two files, linked |
| 2 | Memory and lifetimes: stack vs heap. Value / reference / pointer. When it copies and when it doesn't — prove it by printing addresses |
| 3 | RAII and ownership: `unique_ptr` vs `shared_ptr`. Move semantics, why `std::move` exists. A class that manages a resource and frees it on its own, no naked `new`/`delete` |

**Exit test for phase 1:** open `aria-core/src/adapters/cpu/EkfFusion.cpp`
and understand what every line does — not be able to write it, understand
it. If not, phase 1 gets extended. That's fine.

## Phase 2 — reclaiming aria-core (week 4 onward)

`aria-core` was written by AI. It compiles, it runs at ~80 FPS, and it
can't be defended. Rewriting it by hand, module by module, solves two
problems with one effort: it teaches C++ and it closes the gap that makes
the project unusable in an interview.

Order: smallest module first, not `G2oMapper`. Reference in front, correct
output known, the only work is understanding why.

Later, as the syllabus provides the theory:

| Syllabus week | Unlocks |
|---|---|
| 6-7 (projective geometry) | `G2oMapper`, `SlamPipeline` |
| 9 (TensorRT, quantization) | `YoloTrtDetector`, `TRTInference` |

The course isn't abstract theory — it's the explanation of code that
already exists.

## Books — two, no more

- Stroustrup, *A Tour of C++* — the map. It's short; that's the point
- Meyers, *Effective Modern C++* — the idioms that come up in interviews

## Later (weeks 4-10, per syllabus)

STL and containers · threading, mutex, condition_variable, atomics ·
`cv::Mat` semantics · memory layout and cache locality · TensorRT from C++,
pinned memory, streams.

Concurrency is what both job offers ask for.

## Honest expectation

45 min/day for six months makes you able to defend your own code and pass
a mid-level technical screen. It does not make you a production SDK
designer. That's precisely the gap that needs closing — so it's enough.
