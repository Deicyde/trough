---
declaration: theorem
origin: cited
lean: Mathoverflow518350.mathoverflow_518350
statement: formalized
---

# Mathoverflow 518350

> Let $M$ be an $n \times (n+1)$ matrix such that every row contains each of $1, \ldots, n+1$
> exactly once, with no condition on the columns. Is there always an injective choice of columns
> $j$ such that the entries $M(k, j(k))$ are all distinct? The question asks whether there is a
> counterexample.
>
> *References:*
> - [mathoverflow/518350](https://mathoverflow.net/questions/518350), asked by user
>   [*Dominic van der Zypen*](https://mathoverflow.net/users/8628/dominic-van-der-zypen).

*Quoted from [FormalConjectures/Mathoverflow/518350.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518350.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518350.mathoverflow_518350`

Open: stated without proof.

> Is there an $n \times (n+1)$ matrix whose rows are all permutations of $1, \ldots, n+1$,
> but which has no transversal with distinct entries? Here the symbols and indices are relabelled
> as $\{0, \ldots, n\}$.

```lean
theorem mathoverflow_518350 :
    ∃ (n : ℕ) (M : Matrix (Fin n) (Fin (n + 1)) (Fin (n + 1))),
      (∀ k, Function.Bijective (M k)) ∧ ¬ HasTransversal M
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/518350.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518350.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518350.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518350.lean)
- [mathoverflow/518350](https://mathoverflow.net/questions/518350)
