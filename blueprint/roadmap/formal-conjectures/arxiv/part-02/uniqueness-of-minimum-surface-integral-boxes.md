---
declaration: theorem
origin: cited
lean: Arxiv.«2602.02349».minimum_surface_box_unique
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

*Quoted from [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2602.02349».minimum_surface_box_unique`

Open: stated without proof.

> Is the sorted tuple of edge lengths of a minimum-surface integral box unique for every
> positive volume and every dimension at least two? Rotgé and Tenenbaum write:
> "We leave this question open for the time being" after discussing uniqueness of $(P_{n,k})$.

```lean
theorem minimum_surface_box_unique :
    ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ, 2 ≤ k → ∃! d : SideTuple n k, IsMinimizer d
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean#L140).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean)
- [On integral boxes of minimal surface](https://arxiv.org/abs/2602.02349)
