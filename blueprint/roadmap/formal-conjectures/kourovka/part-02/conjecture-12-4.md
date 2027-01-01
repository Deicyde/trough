---
declaration: theorem
origin: cited
lean: Kourovka.«12.4».kourovka_12_4.parts.i, Kourovka.«12.4».kourovka_12_4.parts.ii
statement: formalized
---

# Conjecture 12.4

> by R. Brandl
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 12.4.

*Quoted from [FormalConjectures/Kourovka/12_4.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_4.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Kourovka.«12.4».kourovka_12_4.parts.i`

Open: stated without proof.

> Let $G$ be a group and assume that we have $[x,y]^{3}=1$ for all $x,y\in G$. Is $G^{\prime}$ of
> finite exponent?
>
> By a result of N. D. Gupta and N. S. Mendelssohn, 1967, we know that $G^{\prime}$ is a 3-group.
>
> Mathlib's commutator is `⁅x, y⁆ = x * y * x⁻¹ * y⁻¹`, which is $[x^{-1},y^{-1}]$ in the
> Notebook's convention $[x,y]=x^{-1}y^{-1}xy$; since the hypothesis is for all $x, y$, the two
> readings agree.

```lean
theorem kourovka_12_4.parts.i :
    ∀ (G : Type) (_ : Group G), (∀ x y : G, ⁅x, y⁆ ^ 3 = 1) →
      ∃ n : ℕ, 0 < n ∧ ∀ g ∈ commutator G, g ^ n = 1
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/12_4.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_4.lean#L45).

## `Kourovka.«12.4».kourovka_12_4.parts.ii`

Open: stated without proof.

> Let $G$ be a group and assume that we have $[x,y]^{3}=1$ for all $x,y\in G$. Is $G$ soluble?

```lean
theorem kourovka_12_4.parts.ii :
    ∀ (G : Type) (_ : Group G), (∀ x y : G, ⁅x, y⁆ ^ 3 = 1) → Group.IsSolvable G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/12_4.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_4.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/12_4.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_4.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
