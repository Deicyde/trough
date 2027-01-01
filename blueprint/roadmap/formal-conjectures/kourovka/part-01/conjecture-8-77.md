---
declaration: theorem
origin: cited
lean: Kourovka.«8.77».kourovka_8_77
statement: formalized
---

# Conjecture 8.77

> by D. G. Fon-Der-Flaass
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 8.77.

*Quoted from [FormalConjectures/Kourovka/8_77.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/8_77.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«8.77».kourovka_8_77`

Open: stated without proof.

> Do there exist strongly regular graphs with parameters $\lambda=0$, $\mu=2$ of degree $k>10$?
> Such graphs are known for $k=5$ and $k=10$, their automorphism groups are primitive permutation
> groups of rank 3.
>
> A strongly regular graph has finitely many vertices, so it is enough to look at graphs on
> `Fin n`. Mathlib's `SimpleGraph.IsSRGWith` also holds for the empty graph with any $k$, so $n > 0$
> is required. The examples for $k=5$ and $k=10$ are the Clebsch graph and the Gewirtz graph.

```lean
theorem kourovka_8_77 :
    ∃ (n k : ℕ) (G : SimpleGraph (Fin n)) (_ : DecidableRel G.Adj), 0 < n ∧ 10 < k ∧
      G.IsSRGWith n k 0 2
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Kourovka/8_77.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/8_77.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/8_77.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/8_77.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
