---
declaration: theorem
origin: cited
lean: Kourovka.«8.72».kourovka_8_72
statement: formalized
---

# Conjecture 8.72

> by C. Y. Tang
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 8.72.

*Quoted from [FormalConjectures/Kourovka/8_72.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/8_72.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«8.72».kourovka_8_72`

Open: stated without proof.

> Does there exist a finitely presented group $G$ which is not free or cyclic of prime order, having
> the property that every proper subgroup of $G$ is free?

```lean
theorem kourovka_8_72 :
    ∃ (G : Type) (_ : Group G), Group.IsFinitelyPresented G ∧ ¬ IsFreeGroup G ∧
      ¬ (Nat.card G).Prime ∧ ∀ H : Subgroup G, H ≠ ⊤ → IsFreeGroup H
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/8_72.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/8_72.lean#L37).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/8_72.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/8_72.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
