---
declaration: theorem
origin: cited
lean: GrunbaumNashWilliamsConjecture.grunbaum_nash_williams_conjecture
statement: formalized
---

# Grünbaum–Nash-Williams conjecture

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Gr%C3%BCnbaum%E2%80%93Nash-Williams_conjecture)
> * [Gr70] Grünbaum, B. (1970). "Polytopes, graphs, and complexes." *Bull. Amer. Math. Soc.* 76,
>   pp. 1131--1201.
> * [NW73] Nash-Williams, C. St. J. A. (1973). "Unexplored and semi-explored territories in graph
>   theory." In *New Directions in the Theory of Graphs*, Academic Press, pp. 149--186.
> * [Gu26] Gu, Q. (2026). "Four-connected toroidal graphs are Hamiltonian: a proof of the
>   Grünbaum–Nash-Williams conjecture." [Hexagon 2612.01537](https://hexagonmath.org/2612.01537).

*Quoted from [FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 1 API statement, counted here but not shown.

## `GrunbaumNashWilliamsConjecture.grunbaum_nash_williams_conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000051](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000051).

> **Grünbaum–Nash-Williams conjecture.**
>
> Every finite $4$-connected toroidal graph has a Hamiltonian cycle. Grünbaum [Gr70] and
> Nash-Williams [NW73] conjectured this. It is proved in [Gu26].

```lean
theorem grunbaum_nash_williams_conjecture [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    (hG : G.IsKConnected 4) (hT : IsToroidal G) : G.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Gr%C3%BCnbaum%E2%80%93Nash-Williams_conjecture)
