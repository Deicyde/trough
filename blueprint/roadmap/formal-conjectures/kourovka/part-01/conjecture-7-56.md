---
declaration: theorem
origin: cited
lean: Kourovka.«7.56».kourovka_7_56.parts.i, Kourovka.«7.56».kourovka_7_56.parts.ii
statement: formalized
---

# Conjecture 7.56

> by N. S. Chernikov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 7.56.

*Quoted from [FormalConjectures/Kourovka/7_56.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/7_56.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Kourovka.«7.56».kourovka_7_56.parts.i`

Open: stated without proof.

> (B. Amberg). Does a group satisfy the minimum condition on subgroups if it is a product of two
> subgroups satisfying the minimum condition on subgroups?
>
> The minimum condition says that every strictly descending chain of subgroups is finite
> (`WellFoundedLT`). The group $G$ is the product of $A$ and $B$ if every element of $G$ is $ab$
> with $a\in A$ and $b\in B$.

```lean
theorem kourovka_7_56.parts.i :
    ∀ (G : Type) (_ : Group G) (A B : Subgroup G), WellFoundedLT (Subgroup A) →
      WellFoundedLT (Subgroup B) → (∀ g : G, ∃ a ∈ A, ∃ b ∈ B, g = a * b) →
        WellFoundedLT (Subgroup G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/7_56.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/7_56.lean#L40).

## `Kourovka.«7.56».kourovka_7_56.parts.ii`

Open: stated without proof.

> (B. Amberg). Does a group satisfy the maximum condition on subgroups if it is a product of two
> subgroups satisfying the maximum condition on subgroups?
>
> The maximum condition says that every strictly ascending chain of subgroups is finite
> (`WellFoundedGT`).

```lean
theorem kourovka_7_56.parts.ii :
    ∀ (G : Type) (_ : Group G) (A B : Subgroup G), WellFoundedGT (Subgroup A) →
      WellFoundedGT (Subgroup B) → (∀ g : G, ∃ a ∈ A, ∃ b ∈ B, g = a * b) →
        WellFoundedGT (Subgroup G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/7_56.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/7_56.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/7_56.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/7_56.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
