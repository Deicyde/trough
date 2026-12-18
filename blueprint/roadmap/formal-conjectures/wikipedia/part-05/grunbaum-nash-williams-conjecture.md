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

*Quoted from [FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 API statement, counted here but not shown.

## `GrunbaumNashWilliamsConjecture.grunbaum_nash_williams_conjecture`

Open: stated without proof.

> **Grünbaum–Nash-Williams conjecture.**
>
> Every finite $4$-connected toroidal graph has a Hamiltonian cycle. Grünbaum [Gr70] and
> Nash-Williams [NW73] conjectured this.

```lean
theorem grunbaum_nash_williams_conjecture [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    (hG : G.IsKConnected 4) (hT : IsToroidal G) : G.IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GrunbaumNashWilliamsConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Gr%C3%BCnbaum%E2%80%93Nash-Williams_conjecture)
