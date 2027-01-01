---
declaration: theorem
origin: cited
lean: Arxiv.«2608.12783».thompson_conjecture, Arxiv.«2608.12783».shi_conjecture
statement: formalized
---

# Characterizing finite simple groups by arithmetic invariants

> For a finite group $G$ let $\mathrm{eo}(G)$ be the set of element orders and $\mathrm{cs}(G)$ the
> set of sizes of conjugacy classes. Shi's conjecture says that a finite group with the same order and
> the same set of element orders as a finite simple group $L$ is isomorphic to $L$, and it has been
> proved. Thompson's conjecture says that a finite group $G$ with trivial center and
> $\mathrm{cs}(G) = \mathrm{cs}(L)$ for a nonabelian finite simple group $L$ is isomorphic to $L$. It
> is proved for all finite simple groups except the alternating groups, and for the alternating groups
> modulo the binary Goldbach conjecture.
>
> *Reference:* [arxiv/2608.12783](https://arxiv.org/abs/2608.12783)
> **Arithmetic invariants for finite simple and related groups**
> by *Andrey V. Vasil'ev*

*Quoted from [FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Arxiv.«2608.12783».thompson_conjecture`

Open: stated without proof.

> **Thompson's conjecture.** Let $L$ be a nonabelian finite simple group and $G$ a finite group
> with trivial center and the same set of conjugacy class sizes as $L$. Then $G \simeq L$.

```lean
theorem thompson_conjecture {G L : Type*} [Group G] [Group L] [Finite G] [Finite L]
    (hL : IsSimpleGroup L) (hnab : ∃ a b : L, a * b ≠ b * a)
    (hZ : Subgroup.center G = ⊥) (hcs : conjClassSizes G = conjClassSizes L) :
    Nonempty (G ≃* L)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean#L48).

## `Arxiv.«2608.12783».shi_conjecture`

Solved: stated here without proof.

> **Shi's conjecture**, proved: a finite group with the same order and the same set of element
> orders as a finite simple group $L$ is isomorphic to $L$.

```lean
theorem shi_conjecture {G L : Type*} [Group G] [Group L] [Finite G] [Finite L]
    (hL : IsSimpleGroup L) (hcard : Nat.card G = Nat.card L)
    (hord : Set.range (orderOf : G → ℕ) = Set.range (orderOf : L → ℕ)) :
    Nonempty (G ≃* L)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.12783/ArithmeticInvariants.lean)
- [arxiv/2608.12783](https://arxiv.org/abs/2608.12783)
