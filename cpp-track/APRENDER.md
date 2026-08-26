# C++ — C01 to C15

Phase 1: foundations. Scheduled at [`PLAN.md`](../PLAN.md) D01–D15, exit
test D16.

## What is not here

Variables, `if`, `for`, `while`, basic functions. I already know how to
program — five years of Python and `aria-guard` prove it. A syntax tour
would be slow and I'd abandon it.

This covers **only what Python didn't teach**: what happens between the
text and the binary, where memory lives, and who is responsible for
freeing it. That is 80% of what makes C++ hard and 100% of what gets
asked in an interview.

The syntax I need I pick up on the way, when I need it.

## Book

Stroustrup, *A Tour of C++* (3rd ed). Short on purpose.

Readings go **by chapter title, not number** — verify against your
edition. Ten to fifteen minutes, no more: the book accompanies, it does
not replace the keyboard.

## The rule

**The AI does not write.** I try it, it compiles or it breaks, and *then*
I ask why.

Always compile with `-Wall -Wextra -fsanitize=address,undefined`. The
sanitizers teach memory management faster than any book, because they say
exactly what broke and where.

---

## From text to binary

| | Concept | Exercise |
|---|---|---|
| **C01** | **Compilation.** What `g++` does. Warnings vs sanitizers: compile time vs run time | One `main.cpp`. Compile by hand. Break it on purpose and read the errors. Overflow an array and watch the sanitizer fire |
| **C02** | **Types and sizes.** `int`, `double`, `bool`, `char`, `auto`. Why size matters when Python never made you think about it | Print `sizeof` of each type. Force an `int` overflow by adding 1 to its max. Try `unsigned` subtracting below zero |
| **C03** | **Functions and the linker.** Declaration vs definition. What a `.h` really is | Split a function into its own `.cpp` + `.h`. Compile each to `.o` and link them. Force a link error on purpose (declare without defining) |
| **C04** | **CMake.** What it actually generates. The build directory. Why it exists when you can already compile by hand | Minimal `CMakeLists.txt` that builds yesterday's code. Look at the `Makefile` it produces. Add the warning flags |
| **C05** | **`const` and references.** By value vs by reference. When it copies and when it doesn't — the interview question | Three functions: by value, by reference, by `const&`. Print addresses inside and outside. Show which one copied |

**Recall:** what is the difference between a compiler warning and a
sanitizer error? What is a link error and why doesn't the compiler catch
it? When does C++ copy an argument?

## Memory

| | Concept | Exercise |
|---|---|---|
| **C06** | **The stack.** Addresses, scope, lifetime. Why locals disappear | Print `&` of three locals. Do addresses go up or down? Return a pointer to a local and watch the disaster |
| **C07** | **Pointers.** `*` and `&`. Pointer arithmetic: why `v[i]` **is** `*(v+i)`. `nullptr` | Walk an array with a pointer instead of an index. Verify `&v[1] - &v[0] == 1` but in bytes it's `sizeof(int)`. Dereference `nullptr` on purpose |
| **C08** | **The heap.** `new` / `delete`. Why it exists when you already have the stack | Allocate on stack and heap, print both addresses. They're in different galaxies. Explain why in one line |
| **C09** | **Leaks and use-after-free.** The cost of nobody cleaning up for you | Leak in a 100-iteration loop with `-fsanitize=address`. Read the report. Then `delete` and access after — use after free |
| **C10** | **Arrays vs `std::vector`.** What each carries. Why `vector` knows its size and an array doesn't | Same overflow as C01 but with `vector`: with `[]` and with `.at()`. Only one warns. Measure `sizeof` of both and explain |

**Recall:** why doesn't an array know its size? What is the difference
between stack and heap? What is use-after-free and why is it dangerous?

## Ownership

This is what gets asked in interviews.

| | Concept | Exercise |
|---|---|---|
| **C11** | **Classes: constructor and destructor. RAII.** The destructor runs on its own when scope ends — that guarantee is the whole idea | A class that opens a file in the constructor and closes it in the destructor, with `cout` in both. Prove it frees itself, even when throwing |
| **C12** | **`unique_ptr`.** Unique ownership. Why it can't be copied | Rewrite the C09 leak with no naked `new`/`delete`. The sanitizer finds nothing |
| **C13** | **`shared_ptr`.** Reference counting, and why it's almost never what you want | Print `use_count()` on copy and on scope exit. Build a reference cycle on purpose: it never frees. That's where `weak_ptr` comes in |
| **C14** | **Copy vs move.** Where the cost Python hid from you comes from | A class with copy and move constructors, both with `cout`. Pass it to functions three ways and watch which one runs |
| **C15** | **`std::move`.** What it actually does (it moves nothing: it marks) | Instrument and verify |

**Recall:** what does RAII guarantee? When `unique_ptr` and when
`shared_ptr`? When is an object moved instead of copied? What does
`std::move` do?

---

## Exit test — D16

Open `aria-core/src/adapters/cpu/EkfFusion.cpp` and understand every
line. Not write it — understand it.

If it doesn't happen, phase 1 extends and the L1 artifact waits. That is
the measurement working, not the plan failing.

## Phase 2 — D25 onward

Reclaiming `aria-core`, module by module, smallest first — not
`G2oMapper`. Reference in front, correct output known; the only work is
understanding why.

`aria-core` was written by AI. It compiles, it runs at ~80 FPS, and it
can't be defended. Rewriting it by hand solves two problems with one
effort: it teaches C++ and it closes the gap that makes the project
unusable in an interview.

| Unlocked by | Module |
|---|---|
| W07 · projective geometry | `G2oMapper`, `SlamPipeline` |
| W11 · TensorRT, quantization | `YoloTrtDetector`, `TRTInference` |

## Later — W09 onward

STL and containers · threading, mutex, condition_variable, atomics ·
`cv::Mat` semantics · memory layout and cache locality · TensorRT from
C++, pinned memory, streams.

Concurrency is what both job offers ask for.

## Books — two, no more

- Stroustrup, *A Tour of C++* — the map. Short; that's the point
- Meyers, *Effective Modern C++* — the idioms that come up in interviews

## Honest expectation

C01–C15 plus phase 2 makes me able to defend my own code and pass a
mid-level technical screen. It does not make me a production SDK
designer. That is precisely the gap that needs closing — so it is enough.
