---
declaration: theorem
origin: cited
lean: Kourovka.«21.28».kourovka_21_28
statement: formalized
---

# Conjecture 21.28

> by T. C. Burness, M. Fusari
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.28.
>
> - [BF24] T. C. Burness and M. Fusari, *On derangements in simple permutation groups*,
>   [arXiv:2409.01043](https://arxiv.org/abs/2409.01043) (2024).

*Quoted from [FormalConjectures/Kourovka/21_28.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_28.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.28».kourovka_21_28`

Open: stated without proof.

> Let $G$ be a finite simple transitive permutation group, and let $\delta(G)$ be the proportion
> of derangements in $G$. Is it true that $\delta(G)\geqslant 89/325$? Note that
> $\delta(G)=89/325$ for the action of the Tits group $G={}^{2}F_{4}(2)^{\prime}$ on the cosets of a
> maximal parabolic subgroup of the form $2^{2}.[2^{8}].S_{3}$.
>
> A permutation group on $\Omega$ is a group acting faithfully on $\Omega$, and a derangement is an
> element with no fixed points. For a cyclic group of prime order $p$ acting regularly (its only
> faithful transitive action), $\delta(G) = (p-1)/p \geqslant 1/2$, so abelian simple groups need
> not be excluded.
>
> It is known that $\delta(G) \geqslant 0.016$ for all sufficiently large finite simple transitive
> groups, and $\delta(G) \geqslant 89/325$ holds for all finite simple primitive groups with
> soluble point stabilisers [BF24].

```lean
theorem kourovka_21_28 :
    ∀ (G : Type) (_ : Group G) (Ω : Type) (_ : MulAction G Ω), Finite G → IsSimpleGroup G →
      FaithfulSMul G Ω → MulAction.IsPretransitive G Ω →
        (89 / 325 : ℚ) ≤ (Nat.card {g : G // ∀ ω : Ω, g • ω ≠ ω} : ℚ) / Nat.card G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_28.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_28.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_28.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_28.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
