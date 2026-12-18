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

*Quoted from [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2610.09474».chromaticNumber_le_three_of_not_isIntegral`

Open: stated without proof.

> **Conjecture 4.3** of the paper: if $\alpha$ has modulus one and is algebraic but not an algebraic
> integer, then $\Gamma_\alpha$ is $3$-colorable.

```lean
theorem chromaticNumber_le_three_of_not_isIntegral (α : ℂ) (hα : ‖α‖ = 1)
    (halg : IsAlgebraic ℚ α) (hint : ¬ IsIntegral ℤ α) :
    (monomialCayleyGraph α).chromaticNumber ≤ 3
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean#L56).

## `Arxiv.«2610.09474».chromaticNumber_le_four`

Open: stated without proof.

> **Conjecture 4.7** of the paper: if $\alpha$ has modulus one, then $\Gamma_\alpha$ is $4$-colorable.

```lean
theorem chromaticNumber_le_four (α : ℂ) (hα : ‖α‖ = 1) :
    (monomialCayleyGraph α).chromaticNumber ≤ 4
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.09474/MonomialCayleyGraphs.lean)
- [arxiv/2610.09474](https://arxiv.org/abs/2610.09474)
