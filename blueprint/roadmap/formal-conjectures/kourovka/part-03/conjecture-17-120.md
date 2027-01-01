---
declaration: theorem
origin: cited
lean: Kourovka.«17.120».kourovka_17_120
statement: formalized
---

# Conjecture 17.120

> by N. S. Chernikov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 17.120.

*Quoted from [FormalConjectures/Kourovka/17_120.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_120.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«17.120».kourovka_17_120`

Open: stated without proof.

> Is a residually finite group all of whose subgroups of infinite index are finite necessarily
> cyclic-by-finite?
>
> A group is cyclic-by-finite if it has a cyclic subgroup of finite index (its normal core is then a
> cyclic normal subgroup of finite index). Mathlib's `Subgroup.index` is $0$ for infinite index.

```lean
theorem kourovka_17_120 :
    ∀ (G : Type) (_ : Group G), Group.ResiduallyFinite G →
      (∀ H : Subgroup G, H.index = 0 → Finite H) →
        ∃ C : Subgroup G, IsCyclic C ∧ C.FiniteIndex
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_120.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_120.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_120.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_120.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
