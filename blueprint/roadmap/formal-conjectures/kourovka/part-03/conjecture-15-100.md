---
declaration: theorem
origin: cited
lean: Kourovka.«15.100».kourovka_15_100
statement: formalized
---

# Conjecture 15.100

> by A. K. Shlëpkin
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.100.

*Quoted from [FormalConjectures/Kourovka/15_100.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_100.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.100».kourovka_15_100`

Open: stated without proof.

> Is a periodic group locally finite if it has a non-cyclic subgroup of order 4 that coincides with
> its centralizer?
>
> A group is locally finite if every finitely generated subgroup is finite.

```lean
theorem kourovka_15_100 :
    ∀ (G : Type) (_ : Group G), IsMulTorsion G → ∀ H : Subgroup G, Nat.card H = 4 →
      ¬ IsCyclic H → Subgroup.centralizer (H : Set G) = H →
        ∀ s : Finset G, Finite (Subgroup.closure (s : Set G))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_100.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_100.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_100.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_100.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
