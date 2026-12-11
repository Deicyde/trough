---
declaration: theorem
origin: cited
lean: Arxiv.«1701.04475».crossing_superlinear, Arxiv.«1701.04475».crossing_superlinear.variants.four_thirds, Arxiv.«1701.04475».crossing_superlinear.variants.fifteen_elevenths, Arxiv.«1701.04475».crossing_superlinear.variants.sixtyseven_fortyninths, Arxiv.«1701.04475».crossing_superlinear.variants.add_three, Arxiv.«1701.04475».crossing_superlinear.variants.four_eq_seven
statement: formalized
---

# Naslund's crossing problem

> Let $\mathbb{F}$ be a field and let $\mathcal{P}$ consist of the two partitions
> $\{\{1, 2\}, \{3, 4\}\}$ and $\{\{1, 3\}, \{2, 4\}\}$ of $\{1, 2, 3, 4\}$. A tensor
> $h : [n]^4 \to \mathbb{F}$ has $\mathcal{P}$-rank $1$ if
> $h(x_1, x_2, x_3, x_4) = a(x_1, x_2) b(x_3, x_4)$ or
> $h(x_1, x_2, x_3, x_4) = c(x_1, x_3) d(x_2, x_4)$. The $\mathcal{P}$-rank of a tensor is the least
> number of tensors of $\mathcal{P}$-rank $1$ with that sum [Nas20, Definition 8].
>
> Naslund asks whether the tensor $\delta(x_1, x_4)\delta(x_2, x_3)$ has superlinear
> $\mathcal{P}$-rank [Nas20, Problem 12]. He notes that a positive answer would improve lower bounds
> for non-commutative circuits. The lower bound $n$ is immediate [Kar23, Question 1.2].
>
> ## Matrix form
>
> Index the rows of an $n^2 \times n^2$ matrix by the pairs $(x_1, x_2)$ and the columns by the pairs
> $(x_3, x_4)$. The tensor $\delta(x_1, x_4)\delta(x_2, x_3)$ becomes the swap matrix $S_n$. A sum of
> $r$ tensors $a(x_1, x_2) b(x_3, x_4)$ is a matrix $B$ of rank at most $r$. A sum of $s$ tensors
> $c(x_1, x_3) d(x_2, x_4)$ is a matrix $C$ whose realignment $\mathcal{R}(C)$ has rank at most $s$.
> So the $\mathcal{P}$-rank is the least value of
> $\operatorname{rank} B + \operatorname{rank} \mathcal{R}(C)$ over all splittings $S_n = B + C$.
> `IsSumOfPRankOne.exists_split` proves the direction that lower bounds need.
>
> The lower bounds below are stated in matrix form, as in their formal proof [Sin26]. They are
> linear in $n$, so they do not answer the question.
>
> *References:*
> * [Nas20] E. Naslund, *The partition rank of a tensor and $k$-right corners in $\mathbb{F}_q^n$*,
>   J. Combin. Theory Ser. A 174 (2020), 105190
>   ([arxiv/1701.04475](https://arxiv.org/abs/1701.04475)). Definition 8 and Problem 12.
> * [Kar23] T. Karam, *The interplay between bounded ranks of tensors arising from partitions*
>   ([arxiv/2310.11356](https://arxiv.org/abs/2310.11356)). Question 1.2 restates the problem.
> * [Sin26] A. Singh, *Lower bounds for Naslund's crossing problem*,
>   https://github.com/Arth-Singh/crossing-lower-bounds. The paper and the Lean proofs of the
>   lower bounds below.

*Quoted from [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 1 open and 5 solved. It also has 2 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«1701.04475».crossing_superlinear`

Open: stated without proof.

> **Naslund's crossing problem** ([Nas20, Problem 12](https://arxiv.org/pdf/1701.04475#page=8)):
> does the tensor $\delta(x_1, x_4)\delta(x_2, x_3)$ on $[n]^4$ have $\mathcal{P}$-rank
> $\gg n^{1 + \varepsilon}$ for some $\varepsilon > 0$ as $n$ grows?
>
> The source does not restrict the field, so the statement is for an arbitrary field $\mathbb{F}$.

```lean
theorem crossing_superlinear (F : Type*) [Field F] :
    ∃ ε > (0 : ℝ), ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ r s : ℕ,
      IsSumOfPRankOne (crossing F n) r s → c * (n : ℝ) ^ (1 + ε) ≤ r + s
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean#L92).

## `Arxiv.«1701.04475».crossing_superlinear.variants.four_thirds`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011).

> For $n \ge 3$, every splitting $S_n = B + C$ of the swap matrix has
> $\operatorname{rank} B + \operatorname{rank} \mathcal{R}(C) \ge 4n/3$ [Sin26, Theorem 1]. So the
> $\mathcal{P}$-rank of the crossing tensor is at least $4n/3$. Equality holds for $n = 3$.

```lean
theorem crossing_superlinear.variants.four_thirds (hn : 3 ≤ n)
    (B C : Matrix (Fin n × Fin n) (Fin n × Fin n) F) (h : swapMat F n = B + C) :
    4 * n ≤ 3 * (B.rank + (realign C).rank)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean, line 143](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean#L143).

## `Arxiv.«1701.04475».crossing_superlinear.variants.fifteen_elevenths`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011).

> For $n \ge 5$, every splitting $S_n = B + C$ of the swap matrix has
> $\operatorname{rank} B + \operatorname{rank} \mathcal{R}(C) \ge 15n/11$ [Sin26, Theorem 2].

```lean
theorem crossing_superlinear.variants.fifteen_elevenths (hn : 5 ≤ n)
    (B C : Matrix (Fin n × Fin n) (Fin n × Fin n) F) (h : swapMat F n = B + C) :
    15 * n ≤ 11 * (B.rank + (realign C).rank)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean#L152).

## `Arxiv.«1701.04475».crossing_superlinear.variants.sixtyseven_fortyninths`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011).

> For $n \ge 7$, every splitting $S_n = B + C$ of the swap matrix has
> $\operatorname{rank} B + \operatorname{rank} \mathcal{R}(C) \ge 67n/49$ [Sin26, Theorem 3].

```lean
theorem crossing_superlinear.variants.sixtyseven_fortyninths (hn : 7 ≤ n)
    (B C : Matrix (Fin n × Fin n) (Fin n × Fin n) F) (h : swapMat F n = B + C) :
    67 * n ≤ 49 * (B.rank + (realign C).rank)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean, line 161](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean#L161).

## `Arxiv.«1701.04475».crossing_superlinear.variants.add_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011).

> For $n \ge 4$, every splitting $S_n = B + C$ of the swap matrix has
> $\operatorname{rank} B + \operatorname{rank} \mathcal{R}(C) \ge n + 3$ [Sin26, Theorem 4]. This
> is the best of the four bounds for $n = 4$ and $n = 5$.

```lean
theorem crossing_superlinear.variants.add_three (hn : 4 ≤ n)
    (B C : Matrix (Fin n × Fin n) (Fin n × Fin n) F) (h : swapMat F n = B + C) :
    n + 3 ≤ B.rank + (realign C).rank
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean#L171).

## `Arxiv.«1701.04475».crossing_superlinear.variants.four_eq_seven`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000011).

> For $n = 4$ the least value of $\operatorname{rank} B + \operatorname{rank} \mathcal{R}(C)$
> over all splittings $S_4 = B + C$ is $7$, over every field [Sin26, Corollary 5].

```lean
theorem crossing_superlinear.variants.four_eq_seven (F : Type*) [Field F] :
    (∃ B C : Matrix (Fin 4 × Fin 4) (Fin 4 × Fin 4) F,
        swapMat F 4 = B + C ∧ B.rank + (realign C).rank = 7) ∧
    ∀ B C : Matrix (Fin 4 × Fin 4) (Fin 4 × Fin 4) F,
        swapMat F 4 = B + C → 7 ≤ B.rank + (realign C).rank
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean, line 180](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean#L180).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/1701.04475/CrossingPartitionRank.lean)
- [arxiv/1701.04475](https://arxiv.org/abs/1701.04475)
