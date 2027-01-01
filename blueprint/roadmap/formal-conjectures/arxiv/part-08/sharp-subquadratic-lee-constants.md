---
declaration: theorem
origin: cited
lean: Arxiv.«2608.25989».sharp_lee_constant, Arxiv.«2608.25989».sharp_lee_constant.variants.fixed_dimension
statement: formalized
---

# Sharp subquadratic Lee constants

> Xing Li compares the Schatten $p$-norm of a sum of matrices with that of the sum of their
> moduli. Equation (1) defines their ratio. For $1\lt p<2$, Problem 4.2 asks for its supremum at
> a fixed matrix order or over all positive orders. [X. Li, *Sharp Concave-Function Transfer
> for Lee-Type Schatten Norm Inequalities*](https://arxiv.org/html/2608.25989#S4).

*Quoted from [FormalConjectures/Arxiv/2608.25989/LeeConstants.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.25989/LeeConstants.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 7 API statements, counted here but not shown.

## `Arxiv.«2608.25989».sharp_lee_constant`

Open: stated without proof.

> Li's Problem 4.2, dimension-independent version. Determine the sharp linear constant for
> $m$ summands and $1\lt p<2$, allowing matrices of every positive order.

```lean
theorem sharp_lee_constant {p : ℝ} (hp₁ : 1 < p) (hp₂ : p < 2) {m : ℕ} (hm : 0 < m) :
    IsLUB (⋃ n : ℕ, leeRatios p m (n + 1)) (sharp_lee_constant.answer p m)
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Arxiv/2608.25989/LeeConstants.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.25989/LeeConstants.lean#L51).

## `Arxiv.«2608.25989».sharp_lee_constant.variants.fixed_dimension`

Open: stated without proof.

> Li's fixed-dimension value question for the same ratio on complex $n\times n$ matrices.

```lean
theorem sharp_lee_constant.variants.fixed_dimension {p : ℝ} (hp₁ : 1 < p) (hp₂ : p < 2)
    {m n : ℕ} (hm : 0 < m) (hn : 0 < n) :
    IsLUB (leeRatios p m n) (fixed_dimension.answer p m n)
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Arxiv/2608.25989/LeeConstants.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.25989/LeeConstants.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2608.25989/LeeConstants.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2608.25989/LeeConstants.lean)
