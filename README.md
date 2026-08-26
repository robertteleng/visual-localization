# visual-localization

Perception, estimation and visual localization for UAVs, built from first
principles.

**[`PLAN.md`](PLAN.md) is the schedule.** Read it every morning. This file
is only the index.

## The two rules

**Paper before code.** If I write `cv2.findHomography` before solving a
DLT by hand via SVD, the day doesn't count. Code verifies; it does not
discover.

**The AI does not write the C++.** Try it, watch it compile or fail,
*then* ask why. This is what keeps `aria-core` from happening twice.

## Three levels

Each level is a **complete, defensible state** — not a fraction of the
next. The last day of each level is a decision: continue, or stop and put
everything into applications.

| | Days | Hours | What I can claim at the end |
|---|---|---|---|
| **L1** | D01–D24 | ~180 | Estimation fundamentals defensible under questioning, and C++ that is mine |
| **L2** | D25–D48 | ~350 | Full pipeline including VIO, and `aria-core` reclaimed |
| **L3** | D49–D72 | ~500 | Edge differentiator closed, capstone on Jetson with measured numbers |

## Naming

One scale for time, three labels for content.

| | Range | Meaning |
|---|---|---|
| `D` | D01–D72 | A day |
| `W` | W01–W12 | A week — 6 days, Sunday off |
| `L` | L1–L3 | A level — 4 weeks |
|  `Cap` |  learncpp | A C++ topic → [`cpp-track/`](cpp-track/) |
| `M` | M1–M12 | A perception module → [`perception-track/`](perception-track/) |
| `S` | S1–S10 | A syllabus block → `syllabus.md` |

Only `D`, `W` and `L` carry a calendar. Content labels never do.

**S is a block, not a week.** Older notes say "semana 7" — that means S7,
a content block, which happens to run during W07. S1 spans W01–W02, and
S6 and S7 share W07. When in doubt, `PLAN.md` wins.

## Tracks

| Track | What it is |
|---|---|
| [`cpp-track/`](cpp-track/) | The structural blocker. The learncpp path, plus the sanitizer method on top |
| [`perception-track/`](perception-track/) | M1–M12. Estimation, fusion and tracking |
| [`context-track/`](context-track/) | The classical pipeline as a black box, and how it fails |

Rule for the context track: **I may use the black box, I may not claim to
understand it.**

## Layout

Four files get opened. Everything else is background.

| Open | When |
|---|---|
| `PLAN.md` | Every morning. What today is |
| `cpp-track/APRENDER.md` | Block 1. The C++ topic for today |
| `cpp-track/CONSULTAR.md` | While coding. Syntax and flags, 10 seconds |
| `syllabus.md` | Block 3. The maths for today |

Work goes in `DNN/` — `cpp/` and `maths/`, paper photos, notes, code.

Background, not opened day to day: `perception-track/` and
`context-track/` hold content for later weeks; `archive/` is pre-restart
history.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install numpy matplotlib
python day01/day01_transformations.py
```
