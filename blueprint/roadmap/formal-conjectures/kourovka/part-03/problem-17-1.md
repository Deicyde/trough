---
declaration: theorem
origin: cited
lean: Kourovka.«17.1».kourovka_17_1
statement: formalized
---

# Problem 17.1

> by I. M. Isaacs (posed by A. Abdollahi)
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 17.1.
>
> A partition of a group is a representation of it as a union of some of its proper subgroups
> (the components) that intersect pairwise trivially (see Problem 15.26 of the notebook).

*Quoted from [FormalConjectures/Kourovka/17_1.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_1.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement and 3 API statements, counted here but not shown.

## `Kourovka.«17.1».kourovka_17_1`

Open: stated without proof.

> (I. M. Isaacs). Does there exist a finite group partitioned by subgroups of equal order not all
> of which are abelian?
>
> It is known that such a group must be of prime exponent (I. M. Isaacs, Pacific J. Math., 49
> (1973), 109–116).
>
> An unrefereed preprint by Ali Uyar (December 15, 2026,
> [doi:10.5281/zenodo.25251120](https://doi.org/10.5281/zenodo.25251120)) claims an affirmative
> solution, with an end-to-end Lean 4 formalization: a group of order $3^9 = 19{,}683$ partitioned
> into $757$ subgroups of order $27$, exactly one of which is nonabelian. The claim has not yet
> been independently verified, so the problem is kept as research open.

```lean
theorem kourovka_17_1 :
    ∃ (G : Type) (_ : Group G) (_ : Finite G) (ι : Type) (_ : Finite ι) (P : ι → Subgroup G),
      IsPartition G P ∧ (∀ i j, Nat.card (P i) = Nat.card (P j)) ∧
        ∃ i, ¬ ∀ a b : P i, a * b = b * a
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_1.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_1.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_1.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_1.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
