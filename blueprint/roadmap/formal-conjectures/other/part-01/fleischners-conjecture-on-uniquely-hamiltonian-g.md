---
declaration: theorem
origin: cited
lean: FleischnerUniquelyHamiltonian.fleischner_conjecture
statement: formalized
---

# Fleischner's conjecture on uniquely Hamiltonian graphs

> *References:*
> * [Open Problem Garden](http://www.openproblemgarden.org/op/4_connected_graphs_are_not_uniquely_hamiltonian)
> * [Fl14] Fleischner, H. (2014). "Uniquely Hamiltonian graphs of minimum degree 4."
>   *J. Graph Theory* 75, pp. 167--177.

*Quoted from [FormalConjectures/Other/FleischnerUniquelyHamiltonian.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/FleischnerUniquelyHamiltonian.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `FleischnerUniquelyHamiltonian.fleischner_conjecture`

Open: stated without proof.

> **Fleischner's conjecture.**
>
> Every $4$-connected graph with a Hamilton cycle has a second Hamilton cycle. Equivalently, no
> $4$-connected graph is uniquely Hamiltonian.
>
> Two Hamilton cycles are different when their edge sets are different.

```lean
theorem fleischner_conjecture :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      IsKConnected G 4 → ¬ G.IsUniquelyHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/FleischnerUniquelyHamiltonian.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/FleischnerUniquelyHamiltonian.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/FleischnerUniquelyHamiltonian.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/FleischnerUniquelyHamiltonian.lean)
- [Open Problem Garden](http://www.openproblemgarden.org/op/4_connected_graphs_are_not_uniquely_hamiltonian)
