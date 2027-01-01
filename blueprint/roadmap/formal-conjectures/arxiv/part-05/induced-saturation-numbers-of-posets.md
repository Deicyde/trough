---
declaration: theorem
origin: cited
lean: Arxiv.«2503.12223».satStar_bounded_or_ge, Arxiv.«2503.12223».satStar_le_linear
statement: formalized
---

# Induced saturation numbers of posets

> A family $F$ of subsets of $[n]$ is $P$-saturated if it contains no induced copy of the finite
> poset $P$, but adding any other set creates one. The induced saturation number
> $\mathrm{sat}^*(n, P)$ is the size of a smallest $P$-saturated family. Keszegh, Lemons, Martin,
> Pálvölgyi and Patkós proved that $\mathrm{sat}^*(n, P)$ is either bounded or at least $\log_2 n$,
> and conjectured that it is either bounded or at least $n + 1$. It is also believed that
> $\mathrm{sat}^*(n, P)$ grows at most linearly in $n$ for every finite poset $P$, which Ivan and
> Jaffe call a major open problem.
>
> *Reference:* [arxiv/2503.12223](https://arxiv.org/abs/2503.12223)
> **Gluing Posets and the Dichotomy of Poset Saturation Numbers**
> by *Maria-Romina Ivan, Sean Jaffe*

*Quoted from [FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2503.12223».satStar_bounded_or_ge`

Open: stated without proof.

> Conjecture of Keszegh, Lemons, Martin, Pálvölgyi and Patkós: for every finite nonempty poset
> $P$, $\mathrm{sat}^*(n, P)$ is either bounded or at least $n + 1$.

```lean
theorem satStar_bounded_or_ge (P : Type) [PartialOrder P] [Fintype P] [Nonempty P] :
    (∃ C : ℕ, ∀ n, satStar n P ≤ C) ∨ ∀ n, n + 1 ≤ satStar n P
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [06 Order, lattices, ordered algebraic structures](../../by-subject/part-01/06-order-lattices-ordered-algebraic-structures/README.md). Declared in [FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean#L60).

## `Arxiv.«2503.12223».satStar_le_linear`

Open: stated without proof.

> It is believed that for every finite poset $P$, $\mathrm{sat}^*(n, P)$ grows at most linearly in
> $n$. The bound is stated for positive dimensions: at $n = 0$ and $P$ the two-element chain, the only
> saturated family is $\{\emptyset\}$, so $\mathrm{sat}^*(0, P) = 1$ while $C \cdot 0 = 0$.

```lean
theorem satStar_le_linear (P : Type) [PartialOrder P] [Fintype P] [Nonempty P] :
    ∃ C : ℕ, ∀ n, 0 < n → satStar n P ≤ C * n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [06 Order, lattices, ordered algebraic structures](../../by-subject/part-01/06-order-lattices-ordered-algebraic-structures/README.md). Declared in [FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2503.12223/PosetSaturation.lean)
- [arxiv/2503.12223](https://arxiv.org/abs/2503.12223)
