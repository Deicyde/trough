---
declaration: theorem
origin: cited
lean: Kourovka.«11.72».kourovka_11_72
statement: formalized
---

# Problem 11.72

> by A. Yu. Olshanskii
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 11.72.

*Quoted from [FormalConjectures/Kourovka/11_72.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_72.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Kourovka.«11.72».kourovka_11_72`

Open: stated without proof.

> Let $V$ be a non-regular variety of groups, that is, the free group $F_{n+1}(V)$ embeds into
> $F_n(V)$ for some $n$. Is every countable group in $V$ embeddable into an $n$-generated group
> in $V$?
>
> Every variety of groups is defined by a set $W$ of identities in countably many variables.

```lean
theorem kourovka_11_72 :
    ∀ (W : Set (FreeGroup ℕ)) (n : ℕ),
      (∃ e : RelativelyFree W (Fin (n + 1)) →* RelativelyFree W (Fin n),
        Function.Injective e) →
      ∀ (G : Type) [Group G], Countable G → Group.SatisfiesLaws W G →
        ∃ (H : Type) (_ : Group H), Group.SatisfiesLaws W H ∧
          (∃ S : Finset H, S.card ≤ n ∧ Subgroup.closure (S : Set H) = ⊤) ∧
          ∃ e : G →* H, Function.Injective e
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_72.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_72.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_72.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_72.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
