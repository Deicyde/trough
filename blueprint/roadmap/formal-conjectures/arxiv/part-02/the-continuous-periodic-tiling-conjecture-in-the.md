---
declaration: theorem
origin: cited
lean: Arxiv.«2211.15847».continuous_periodic_tiling_conjecture_dim_two, Arxiv.«2211.15847».periodic_tiling_conjecture, Arxiv.«2211.15847».periodic_tiling_conjecture.variants.dim_three, Arxiv.«2211.15847».periodic_tiling_conjecture.variants.dim_le_two, Arxiv.«2211.15847».periodic_tiling_conjecture.variants.euclidean_dim_three, Arxiv.«2211.15847».periodic_tiling_conjecture.variants.openai
statement: formalized
---

# The continuous periodic tiling conjecture in the plane, and the periodic tiling conjecture

> A finite set $F \subseteq \mathbb{Z}^d$ *tiles* $\mathbb{Z}^d$ by translations if there is a set
> $A \subseteq \mathbb{Z}^d$ such that every point of $\mathbb{Z}^d$ is uniquely $f + a$ with
> $f \in F$ and $a \in A$. The periodic tiling conjecture asserts that every such $F$ also tiles
> $\mathbb{Z}^d$ with a translation set $A$ that is invariant under a subgroup of finite index.
>
> Greenfeld and Tao ask (Question 10.2 of [arxiv/2211.15847]) whether the continuous periodic tiling
> conjecture holds in $\mathbb{R}^2$: does every bounded measurable set of positive measure that
> tiles $\mathbb{R}^2$ by translations, up to null sets, also tile it with a fully periodic
> translation set? This is open. It is known for topological disks [Ke92] and for convex tiles in
> every dimension [Ve54], [McM80], and it fails in $\mathbb{R}^3$ [OAI26].
>
> *References:*
> - [LW96] J. C. Lagarias and Y. Wang, *Tiling the line with translates of one tile*,
>   Invent. Math. 124 (1996), 341–365.
> - [Ne77] D. J. Newman, *Tesselation of integers*, J. Number Theory 9 (1977), 107–111.
> - [Bh20] S. Bhattacharya, *Periodicity and decidability of tilings of $\mathbb{Z}^2$*,
>   Amer. J. Math. 142 (2020), 255–266.
> - [Ke92] R. Kenyon, *Rigidity of planar tilings*, Invent. Math. 107 (1992), 637–651.
> - [Ve54] B. A. Venkov, *On a class of Euclidean polyhedra*,
>   Vestnik Leningrad Univ. Ser. Mat. Fiz. Him. 9 (1954), 11–31.
> - [McM80] P. McMullen, *Convex bodies which tile space by translation*,
>   Mathematika 27 (1980), 113–121.
> - [arxiv/2211.15847](https://arxiv.org/abs/2211.15847)
>   **A counterexample to the periodic tiling conjecture**
>   by *Rachel Greenfeld and Terence Tao*, Ann. of Math. 200 (2024), 301–363.
> - [OAI26] OpenAI, *A translational tile with no fully periodic tiling in dimension three*.
>   OpenAI Math Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf

*Quoted from [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 1 open and 5 solved. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2211.15847».continuous_periodic_tiling_conjecture_dim_two`

Open: stated without proof.

> **The continuous periodic tiling conjecture in the plane** ([arxiv/2211.15847], Question 10.2):
> if a bounded measurable set $\Sigma \subseteq \mathbb{R}^2$ of positive measure tiles
> $\mathbb{R}^2$ by translations, up to null sets, does it also tile $\mathbb{R}^2$ with a fully
> periodic translation set?
>
> This is open. It holds when $\Sigma$ is a topological disk [Ke92] and when $\Sigma$ is convex
> [Ve54], [McM80]. The analogous statements hold in $\mathbb{R}$ [LW96] and fail in $\mathbb{R}^3$
> [OAI26]; see `periodic_tiling_conjecture.variants.euclidean_dim_three`.

```lean
theorem continuous_periodic_tiling_conjecture_dim_two :
    ∀ Ω : Set (Fin 2 → ℝ), Bornology.IsBounded Ω → NullMeasurableSet Ω volume →
      0 < volume Ω → (∃ A, AETiles Ω A) → ∃ A, AETiles Ω A ∧ EuclideanFullyPeriodic A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L133).

## `Arxiv.«2211.15847».periodic_tiling_conjecture`

Solved: stated here without proof.

> **The periodic tiling conjecture** [LW96]: if a finite set $F \subseteq \mathbb{Z}^d$ tiles
> $\mathbb{Z}^d$ by translations, then it also tiles $\mathbb{Z}^d$ with a fully periodic
> translation set.
>
> It is false. Greenfeld and Tao disproved it in a large dimension $d$
> [arxiv/2211.15847]. An internal OpenAI model found a counterexample in dimension three in
> September 2026 [OAI26]; see `periodic_tiling_conjecture.variants.dim_three` and OpenAI's Lean
> proof.

```lean
theorem periodic_tiling_conjecture :
    ¬ ∀ (d : ℕ) (F : Finset (Fin d → ℤ)), (∃ A, Tiles F A) →
      ∃ A, Tiles F A ∧ FullyPeriodic A
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean, line 149](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L149).

## `Arxiv.«2211.15847».periodic_tiling_conjecture.variants.dim_three`

Solved: stated here without proof.

> The periodic tiling conjecture fails in $\mathbb{Z}^3$: there is a finite tile of
> $\mathbb{Z}^3$ with no fully periodic tiling. Greenfeld and Tao asked whether this holds
> [arxiv/2211.15847]; it was proved by an internal OpenAI model in September 2026 [OAI26].

```lean
theorem periodic_tiling_conjecture.variants.dim_three :
    ∃ F : Finset (Fin 3 → ℤ), (∃ A, Tiles F A) ∧ ∀ A, Tiles F A → ¬ FullyPeriodic A
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean, line 160](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L160).

## `Arxiv.«2211.15847».periodic_tiling_conjecture.variants.dim_le_two`

Solved: stated here without proof.

> The periodic tiling conjecture holds in dimensions $d \le 2$: Newman proved it for $d = 1$
> [Ne77] and Bhattacharya for $d = 2$ [Bh20]. OpenAI's Lean proof includes both cases, as the
> minimality part of its statement.

```lean
theorem periodic_tiling_conjecture.variants.dim_le_two (d : ℕ) (hd : d ≤ 2)
    (F : Finset (Fin d → ℤ)) (hF : ∃ A, Tiles F A) : ∃ A, Tiles F A ∧ FullyPeriodic A
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean, line 170](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L170).

## `Arxiv.«2211.15847».periodic_tiling_conjecture.variants.euclidean_dim_three`

Solved: stated here without proof.

> The Euclidean version fails in $\mathbb{R}^3$: the union of unit cubes over the tile of
> `periodic_tiling_conjecture.variants.dim_three` tiles $\mathbb{R}^3$ by translations, up to null
> sets, but never with a fully periodic translation set [OAI26]. The case of $\mathbb{R}^2$ is open;
> see `continuous_periodic_tiling_conjecture_dim_two`.

```lean
theorem periodic_tiling_conjecture.variants.euclidean_dim_three :
    ∃ F : Finset (Fin 3 → ℤ), (∃ A, AETiles (Thickening F) A) ∧
      ∀ A, AETiles (Thickening F) A → ¬ EuclideanFullyPeriodic A
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean, line 181](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L181).

## `Arxiv.«2211.15847».periodic_tiling_conjecture.variants.openai`

Solved: stated here without proof.

> The statement of OpenAI's Lean proof [OAI26]: a nonempty finite tile of $\mathbb{Z}^3$ with no
> fully periodic tiling, whose union of unit cubes tiles $\mathbb{R}^3$ but never periodically,
> and $3$ is the least dimension with such a tile.

```lean
theorem periodic_tiling_conjecture.variants.openai :
    (∃ T : Finset (Fin 3 → ℤ), T.Nonempty ∧
      (∃ A : Set (Fin 3 → ℤ), Tiles T A) ∧
      (∀ A : Set (Fin 3 → ℤ), Tiles T A → ¬ FullyPeriodic A) ∧
      (∃ A : Set (Fin 3 → ℝ), AETiles (Thickening T) A) ∧
      (∀ A : Set (Fin 3 → ℝ), AETiles (Thickening T) A → ¬ EuclideanFullyPeriodic A)) ∧
    IsLeast {d : ℕ | ∃ T : Finset (Fin d → ℤ), T.Nonempty ∧ (∃ A, Tiles T A) ∧
      ∀ A, Tiles T A → ¬ FullyPeriodic A} 3
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean, line 192](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L192).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean)
- [arxiv/2211.15847](https://arxiv.org/abs/2211.15847)
