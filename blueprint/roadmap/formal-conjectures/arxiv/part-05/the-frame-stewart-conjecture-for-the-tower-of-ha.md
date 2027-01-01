---
declaration: theorem
origin: cited
lean: Arxiv.«2505.12941».frame_stewart
statement: formalized
---

# The Frame–Stewart conjecture for the Tower of Hanoi

> To transfer a tower of $n$ disks, the Frame–Stewart algorithm moves the top $t$ disks to
> a spare peg, transfers the other $n-t$ disks using one fewer peg, then restores the top
> $t$ disks on the target. The conjecture asserts that minimizing over these splits gives
> the fewest moves among all legal transfers.
>
> * Abhiram Menon, *On the Optimal General Solution to the Multi-Peg Tower of Hanoi*,
>   [arXiv:2505.12941](https://arxiv.org/abs/2505.12941), §2, Definitions 1 and 2 and equation (1).

*Quoted from [FormalConjectures/Arxiv/2505.12941/FrameStewart.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.12941/FrameStewart.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 7 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2505.12941».frame_stewart`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000099&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000099&version=1).

> **Frame–Stewart conjecture.** With $p\ge 3$ pegs and $n\ge 1$ disks, the Frame–Stewart
> recurrence gives the minimum length of a legal transfer between distinct pegs.
>
> See agolkjaoi's Lean proof in
> [Palomar v1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000099&version=1).

```lean
theorem frame_stewart (p n : ℕ) (hp : 3 ≤ p) (hn : 1 ≤ n) (s t : Fin p) (hst : s ≠ t) :
    IsLeast (transferLengths n s t) (frameStewart p n)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2505.12941/FrameStewart.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.12941/FrameStewart.lean#L117).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2505.12941/FrameStewart.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.12941/FrameStewart.lean)
