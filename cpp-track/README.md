# C++ track

~52 hours total. Starts week 1, not week 4.

## Why this exists

Every job in embedded vision asks for C++. Starting the syllabus's 45-hour
C++ block cold in week 4 means losing days to the toolchain instead of to
ownership and move semantics.

So weeks 1-3 add a warm-up: **mechanics only, no concepts.** Build systems,
compilation, tests. By week 4 the environment is already standing and the
real material lands on someone who can compile.

## Hard constraint

This time comes out of the **code** block, never out of paper or recall.

In derivation weeks the code block is light — 20 lines of NumPy verifying
what was just derived by hand. That's where the 45 minutes come from.

Paper stays at 2 h. Recall stays at 1 h. Non-negotiable.

## Warm-up (weeks 1-3) — 45 min × 3 days/week ≈ 7 h

Mechanics. Nothing conceptual — that's what weeks 4-5-9 are for.

| Week | Sessions | Goal |
|---|---|---|
| 1 | Wed, Thu, Fri | Toolchain: compile a single file by hand. Then a minimal `CMakeLists.txt`. Then a second file and link them |
| 2 | Mon, Wed, Fri | Tests that run: add a test target (Catch2 or GoogleTest). Red test, green test. Basic pointers and references |
| 3 | Mon, Wed, Fri | Eigen: install, `Eigen::Matrix2d`, multiply a matrix by a vector. Rebuild day 1's four transformations in C++ |

The week 3 goal is deliberate: same content as day 1, different language.
The linear algebra is already understood, so all the friction that shows up
is C++ friction — which is exactly what needs to be isolated.

## Main blocks (weeks 4-10) — 45 h

Per the syllabus, unchanged. Anchored to concurrent content:

| Block | Week | Content |
|---|---|---|
| 1a | 4 | Stack vs heap. Value / reference / pointer |
| 1b | 4 | RAII. Ownership. `unique_ptr` / `shared_ptr` |
| 1c | 4 | Move semantics. Copy vs move |
| 2a | 5 | Memory layout. Cache locality |
| 2b | 5 | `cv::Mat` — header vs data, shallow vs deep copy |
| 2c | 5 | Threading. Producer/consumer with a ring buffer |
| 3a-3c | 9 | TensorRT from C++. Pinned memory, streams. Cross-compilation |

## Checkpoint — end of week 3

If C++ turns out to be more engaging than the maths, that's real information
about which career this is heading toward. Revisit the plan then, with data
rather than impressions.
