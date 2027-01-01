---
declaration: theorem
origin: cited
lean: Arxiv.«2602.02349».minimum_surface_box_unique, Arxiv.«2602.02349».minimum_surface_box_unique.variants.ge_three
statement: formalized
---

# Uniqueness of minimum-surface integral boxes

> For positive volume $n$ and dimension $k\ge 2$, minimize the surface of a box with positive
> integer edges and product exactly $n$. Rotgé and Tenenbaum ask whether the minimizing tuple
> of edge lengths is unique after arranging its entries in increasing order. They prove
> uniqueness in dimension two and report numerical verification for dimensions three through
> five and volumes at most $10^8$.
>
> Every edge of a positive integer box of volume $n$ is at most $n$, so a finite tuple type
> contains every admissible box. The objective is half the surface, which has the same
> minimizers as the surface itself.
>
> *References:*
> * J. Rotgé and G. Tenenbaum,
>   [On integral boxes of minimal surface](https://arxiv.org/abs/2602.02349),
>   Introduction, the question following equation (1.1).
> * [OEIS A075777](https://oeis.org/A075777), the three-dimensional exact-volume surface count.
> * [OEIS A400004](https://oeis.org/A400004), a related problem allowing volume at least $n$.
> * A. Voskresenskii,
>   *Dimensional Classification and Higher-Dimensional Non-Uniqueness of Minimum-Surface Integral
>   Boxes* (2026),
>   https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000241&version=1.

*Quoted from [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 10 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2602.02349».minimum_surface_box_unique`

Proved here.

> Is the sorted tuple of edge lengths of a minimum-surface integral box unique for every
> positive volume and every dimension at least two? Rotgé and Tenenbaum write:
> "We leave this question open for the time being" after discussing uniqueness of $(P_{n,k})$.
>
> The answer is negative. Robert Smith found two distinct sorted minimizers of volume
> $3232819590$ in dimension three, $(1183,1617,1690)$ and $(1274,1365,1859)$.
> Both have half-surface area $6644911$. See [Section 1](https://certxiv.org/abs/certxiv:2612.00057).

```lean
theorem minimum_surface_box_unique :
    ¬ ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ, 2 ≤ k → ∃! d : SideTuple n k, IsMinimizer d
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean#L150).

## `Arxiv.«2602.02349».minimum_surface_box_unique.variants.ge_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000241&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000241&version=1).

> In every dimension $k \ge 3$, there exists a positive volume $n \ge 1$ for which the sorted
> minimum-surface integral box is not unique. Proved and formalized in
> [PALOMAR-2026-12-25-000241](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000241)
> by exhibiting the nine-prime squarefree volume
>
> $$N = 4027 \cdot 6397 \cdot 8101 \cdot 93861839 \cdot 154582871 \cdot 197475821
>   \cdot 1829498161 \cdot 2905031119 \cdot 3678506239$$
>
> with two distinct sorted three-dimensional minimizers
> $(2208912333333881079941, 2289889341160361544563, 2311118723759292762857)$ and
> $(2208700892258189993837, 2291036342632678471331, 2310182802962181785873)$,
> and lifting non-uniqueness from dimension $k$ to $k + 1$ by adjoining any prime $p > n$ via the
> surface lower-bound inequality $S_{k+1}(n p) \ge n + p S_k(n)$.

```lean
theorem minimum_surface_box_unique.variants.ge_three :
    ∀ k : ℕ, 3 ≤ k → ∃ n : ℕ, 1 ≤ n ∧ ¬ ∃! d : SideTuple n k, IsMinimizer d
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean, line 217](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean#L217).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean)
- [On integral boxes of minimal surface](https://arxiv.org/abs/2602.02349)
