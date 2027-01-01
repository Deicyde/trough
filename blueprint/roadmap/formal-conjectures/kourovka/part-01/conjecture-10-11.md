---
declaration: theorem
origin: cited
lean: Kourovka.«10.11».kourovka_10_11
statement: formalized
---

# Conjecture 10.11

> by R. I. Grigorchuk
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 10.11.

*Quoted from [FormalConjectures/Kourovka/10_11.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/10_11.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«10.11».kourovka_10_11`

Open: stated without proof.

> Is it true that every finitely presented group contains either a free subsemigroup on two generators
> or a nilpotent subgroup of finite index?
>
> The elements $a,b$ generate a free subsemigroup on two generators if distinct non-empty words in
> $a$ and $b$ (without inverses) have distinct values.

```lean
theorem kourovka_10_11 :
    ∀ (G : Type) (_ : Group G), Group.IsFinitelyPresented G →
      (∃ a b : G, Function.Injective (FreeSemigroup.lift ![a, b])) ∨
        ∃ H : Subgroup G, H.FiniteIndex ∧ Group.IsNilpotent H
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/10_11.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/10_11.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/10_11.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/10_11.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
