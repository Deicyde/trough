---
declaration: theorem
origin: cited
lean: Kourovka.«18.61».kourovka_18_61
statement: formalized
---

# Conjecture 18.61

> by D. V. Lytkina
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.61.

*Quoted from [FormalConjectures/Kourovka/18_61.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_61.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«18.61».kourovka_18_61`

Open: stated without proof.

> Is a 2-group nilpotent if all its finite subgroups are nilpotent of class at most 3? This is true
> if 3 is replaced by 2.
>
> A $2$-group is a group in which the order of every element is a power of $2$ (`IsPGroup 2 G`).
> A group is nilpotent of class at most $3$ exactly when the fourth term of its lower central
> series is trivial; in Mathlib's indexing this is `Subgroup.lowerCentralSeries H 3 = ⊥`.

```lean
theorem kourovka_18_61 :
    ∀ (G : Type) (_ : Group G), IsPGroup 2 G →
      (∀ H : Subgroup G, Finite H → Subgroup.lowerCentralSeries H 3 = ⊥) →
        Group.IsNilpotent G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_61.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_61.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_61.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_61.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
