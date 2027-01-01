---
declaration: theorem
origin: cited
lean: Arxiv.«2610.09474».chromaticNumber_le_three_of_not_isIntegral, Arxiv.«2610.09474».chromaticNumber_le_four
statement: formalized
---

# Coloring monomial Cayley graphs

> For a complex number $\alpha$ of modulus one, the monomial Cayley graph $\Gamma_\alpha$ has the ring
> $\mathbb{Z}[\alpha]$ as its vertex set, and two vertices are adjacent when their difference is
> $\pm \alpha^n$ for some $n \ge 0$. Every edge has length one, so $\Gamma_\alpha$ is a unit-distance
> graph in the plane.
>
> The paper shows that $\chi(\Gamma_\alpha) \le 4$ when $\alpha$ is algebraic and not an algebraic
> integer, and that $\chi(\Gamma_\alpha) \le 3$ when the primitive integer minimal polynomial of
> $\alpha$ has leading coefficient at least three. It conjectures that three colors suffice for every
> algebraic $\alpha$ that is not an algebraic integer, and that four colors suffice for every $\alpha$
> of modulus one.
>
> *Reference:* [arxiv/2610.09474](https://arxiv.org/abs/2610.09474)
> **Coloring Monomial Cayley Graphs: The One-Parameter Case**
> by *Jonathan Davidson*

*Quoted from [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Arxiv.«2610.09474».chromaticNumber_le_three_of_not_isIntegral`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000121&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000121&version=1).

> **Conjecture 4.3** of the paper (disproved): if $\alpha$ has modulus one and is algebraic but not
> an algebraic integer, then $\Gamma_\alpha$ is $3$-colorable.
>
> This conjecture is false: letting $y \in (-1/2, 0)$ be a root of
> $1 + Y (Y^2 - 4) (Y + 1) (2Y^2 - 3)$ and $\alpha = (y + i\sqrt{4 - y^2}) / 2$, the graph
> $\Gamma_\alpha$ is not $3$-colorable (verified in Lean 4 in `PALOMAR-2026-12-25-000121`).

```lean
theorem chromaticNumber_le_three_of_not_isIntegral :
    ¬ (∀ (α : ℂ), ‖α‖ = 1 → IsAlgebraic ℚ α → ¬ IsIntegral ℤ α →
      (monomialCayleyGraph α).chromaticNumber ≤ 3)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean#L61).

## `Arxiv.«2610.09474».chromaticNumber_le_four`

Open: stated without proof.

> **Conjecture 4.7** of the paper: if $\alpha$ has modulus one, then $\Gamma_\alpha$ is $4$-colorable.

```lean
theorem chromaticNumber_le_four (α : ℂ) (hα : ‖α‖ = 1) :
    (monomialCayleyGraph α).chromaticNumber ≤ 4
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean#L70).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean)
- [arxiv/2610.09474](https://arxiv.org/abs/2610.09474)
