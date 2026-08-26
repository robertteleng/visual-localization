# C++ track

The structural blocker. It blocks the same way at Embention, at PLD Space
and everywhere else on the target list — so it gets block 1 of every day,
1.5 h, while attention is intact.

**Content:** [`SYLLABUS.md`](SYLLABUS.md) — C01 to C15.
**Schedule:** [`PLAN.md`](../PLAN.md) — D01–D15, exit test D16, phase 2
from D25.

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

## Two phases

**Phase 1 · C01–C15.** No existing code yet. Reading `aria-core` without
knowing what a `unique_ptr` is teaches copying, not C++.

**Phase 2 · from D25.** Reclaiming `aria-core` by hand, module by module.
The course isn't abstract theory — it's the explanation of code that
already exists.

## Layout

```
cpp-track/
├── SYLLABUS.md    C01–C15, content
└── dayNN/         one directory per PLAN day
```
