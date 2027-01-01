---
declaration: theorem
origin: cited
lean: DavenportConstantRankThree.davenport_constant_rank_three, DavenportConstantRankThree.davenport_constant_rank_three.variants.prime_power, DavenportConstantRankThree.davenport_constant_rank_three.variants.rank_two
statement: formalized
---

# The Davenport Constant Conjecture for Rank-Three Finite Abelian Groups

> For a finite additive abelian group $G$, the *Davenport constant* $\mathsf{D}(G)$ is the smallest
> positive integer $d$ such that every sequence of length at least $d$ over $G$ contains a nonempty
> subsequence whose terms sum to $0$.
>
> Writing $G \cong \mathbb{Z}/n_1\mathbb{Z} \oplus \dots \oplus \mathbb{Z}/n_r\mathbb{Z}$ with
> $1 < n_1 \mid n_2 \mid \dots \mid n_r$, the elementary lower bound
>
> $$
>   \mathsf{D}(G) \ge 1 + \sum_{i=1}^r (n_i - 1)
> $$
>
> always holds. Olson (1969) proved equality for all finite abelian $p$-groups and for all groups of
> rank $r \le 2$. Geroldinger and Schneider (1992) showed that equality can fail for rank $r \ge 4$.
> Whether equality holds for every finite abelian group of rank $3$ remains a central open conjecture
> in zero-sum theory.
>
> *References:*
> - [Wikipedia: Davenport constant](https://en.wikipedia.org/wiki/Davenport_constant)
> - [arXiv:2611.20197](https://arxiv.org/abs/2611.20197) *Integral zero-sum incidence identities and
>   Davenport constants in rank three* (2026).
> - J. E. Olson, *A combinatorial problem on finite Abelian groups, I*, J. Number Theory 1(1)
>   (1969), 8–10. [doi:10.1016/0022-314X(69)90021-3](https://doi.org/10.1016/0022-314X(69)90021-3)
> - J. E. Olson, *A combinatorial problem on finite Abelian groups, II*, J. Number Theory 1(2)
>   (1969), 195–199. [doi:10.1016/0022-314X(69)90037-7](https://doi.org/10.1016/0022-314X(69)90037-7)
> - A. Geroldinger and R. Schneider, *On Davenport's constant*, J. Combin. Theory Ser. A 61(1)
>   (1992), 147–152.
>   [doi:10.1016/0097-3165(92)90061-X](https://doi.org/10.1016/0097-3165(92)90061-X)

*Quoted from [FormalConjectures/Paper/DavenportConstantRankThree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/DavenportConstantRankThree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements, counted here but not shown.

## `DavenportConstantRankThree.davenport_constant_rank_three`

Open: stated without proof.

> **The Davenport Constant Conjecture for Rank-Three Finite Abelian Groups**.
>
> For all positive integers $n_1, n_2, n_3 \ge 1$ with $n_1 \mid n_2$ and $n_2 \mid n_3$,
>
> $$
>   \mathsf{D}(\mathbb{Z}/n_1\mathbb{Z} \times \mathbb{Z}/n_2\mathbb{Z} \times \mathbb{Z}/n_3\mathbb{Z})
>     = n_1 + n_2 + n_3 - 2.
> $$

```lean
theorem davenport_constant_rank_three (n₁ n₂ n₃ : ℕ)
    (hn₁ : 1 ≤ n₁) (hn₂ : 1 ≤ n₂) (hn₃ : 1 ≤ n₃) (h12 : n₁ ∣ n₂) (h23 : n₂ ∣ n₃) :
    davenportConstant (ZMod n₁ × ZMod n₂ × ZMod n₃) = n₁ + n₂ + n₃ - 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/DavenportConstantRankThree.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/DavenportConstantRankThree.lean#L73).

## `DavenportConstantRankThree.davenport_constant_rank_three.variants.prime_power`

Solved: stated here without proof.

> **Olson's theorem for rank-three $p$-groups** (Olson 1969).
>
> For every prime $p$ and exponents $a \le b \le c$,
>
> $$
>   \mathsf{D}(\mathbb{Z}/p^a\mathbb{Z} \times \mathbb{Z}/p^b\mathbb{Z} \times \mathbb{Z}/p^c\mathbb{Z})
>     = p^a + p^b + p^c - 2.
> $$

```lean
theorem davenport_constant_rank_three.variants.prime_power (p a b c : ℕ)
    (hp : p.Prime) (hab : a ≤ b) (hbc : b ≤ c) :
    davenportConstant (ZMod (p ^ a) × ZMod (p ^ b) × ZMod (p ^ c)) =
      p ^ a + p ^ b + p ^ c - 2
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/DavenportConstantRankThree.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/DavenportConstantRankThree.lean#L88).

## `DavenportConstantRankThree.davenport_constant_rank_three.variants.rank_two`

Solved: stated here without proof.

> **Olson's theorem for rank-two finite abelian groups** (Olson 1969).
>
> For all positive integers $n_1, n_2 \ge 1$ with $n_1 \mid n_2$,
>
> $$
>   \mathsf{D}(\mathbb{Z}/n_1\mathbb{Z} \times \mathbb{Z}/n_2\mathbb{Z}) = n_1 + n_2 - 1.
> $$

```lean
theorem davenport_constant_rank_three.variants.rank_two (n₁ n₂ : ℕ)
    (hn₁ : 1 ≤ n₁) (hn₂ : 1 ≤ n₂) (h12 : n₁ ∣ n₂) :
    davenportConstant (ZMod n₁ × ZMod n₂) = n₁ + n₂ - 1
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/DavenportConstantRankThree.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/DavenportConstantRankThree.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/DavenportConstantRankThree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/DavenportConstantRankThree.lean)
- [Wikipedia: Davenport constant](https://en.wikipedia.org/wiki/Davenport_constant)
