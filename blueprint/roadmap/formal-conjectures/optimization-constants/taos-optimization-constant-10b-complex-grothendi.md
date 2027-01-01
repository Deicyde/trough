---
declaration: theorem
origin: cited
lean: Constant10b.grothendieck_set_bounded, Constant10b.c10b_lower_bound, Constant10b.c10b_upper_bound, Constant10b.c10b_eq, Constant10b.c10b_eq_haagerup
statement: formalized
---

# Tao's Optimization Constant 10b / Complex Grothendieck Constant

> *Reference:* [Tao's optimization constant 10b](https://teorth.github.io/optimizationproblems/constants/10b.html)
>
> Formulation from [MathWorld](https://mathworld.wolfram.com/GrothendiecksConstant.html):
> Let `m ∈ ℕ` and `A` be a complex `m × m` matrix such that for all complex numbers `s 1,...,s m`
> and `t 1,...,t m` satisfying `|s i|, |t j|≤ 1` it holds `|∑ (A i j) * (s i) * (t j)| ≤ 1`.
> Let `n ∈ ℕ` and `x 1,...,x m` and `y 1,...,y m` be complex vectors in `ℂ ^ n` with
> `‖x i‖, ‖y j‖ ≤ 1`. The complex Grothendieck constant `C10b` is the smallest number independent
> of `n` and `m` for which  `|∑ (A i j) * ⟪x i, y j⟫_ℂ| ≤ C10b` for every such matrix `A` and all
> such vectors `x i, y j`.
>
> In [Haa87] Haagerup doubted that his upper bound is the exact value of `C10b`
> and proposed the smaller candidate `1/(∫_0^(π/2) (cos^2 θ)/√(1+sin^2 θ) dθ) ≈ 1.40458`
>
> Recent progress [HJM26] showed `1.4 < C10b < 1.404898554745441`, though the computational result
> is yet to be independently verified. Haagerup's candidate lies in between these bounds.
>
> *Remarks:* Shifting to 0 indexing in this formalization to follow lean conventions.
> By zero padding, the square matrix formulation used in this file immediately generalizes to a
> rectangular matrix formulation.
> The inequality is normalized for matrices where the factor after the constant on the right hand
> side is one, captured by the matrix property (see `HasMatrixProperty`).
> [Tao's optimization constant 10b] asks for `m` and `n` to be positive integers.
> However, them being zero leads to trivial cases, so allowing `m n : ℕ` is an equivalent
> formulation, which is used here for simplicity.
>
> ## References
>
> - [GFL26] Guo, S., Fang, E. X., Lu, J. An Improved Lower Bound for the Complex Grothendieck
>   Constant (2026) arXiv:2609.07000 [math.FA]
> - [Gro53] A. Grothendieck, Résumé de la théorie métrique des produits tensoriels topologiques,
>   Bol. Soc. Mat. São Paulo 8 (1953), 1-79.
> - [Haa87] U. Haagerup, A new upper bound for the complex Grothendieck constant,
>   Israel J. Math. 60 (1987), 199–224.
> - [HJM26] S. Heilman and C. Jones and G. Malavolta, Sharper Bounds for the Complex Grothendieck Constant, arXiv:2609.25462 [math.FA].
> - [Pis12] G. Pisier, Grothendieck’s theorem, past and present,
>   Bull. Amer. Math. Soc. 49 (2012), 237-323.

*Quoted from [FormalConjectures/OptimizationConstants/10b.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 2 open and 3 solved. It also has 2 test statements, counted here but not shown.

## `Constant10b.grothendieck_set_bounded`

Solved: stated here without proof.

> There exists a finite bound in the Grothendieck inequality that is universal in dimension.
> This can be quickly deduced from the real bound established in [Gro53], see [Pis12].

```lean
theorem grothendieck_set_bounded : BddAbove grothendieckSet
```

Category `research solved`; AMS [42 Harmonic analysis on Euclidean spaces](../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/OptimizationConstants/10b.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean#L133).

## `Constant10b.c10b_lower_bound`

Solved: stated here without proof.

> A lower bound, proven by Guo, S., Fang, E. X., Lu, J. in [GFL26].

```lean
theorem c10b_lower_bound : 1.35584631827168 < C10b
```

Category `research solved`; AMS [42 Harmonic analysis on Euclidean spaces](../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/OptimizationConstants/10b.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean#L145).

## `Constant10b.c10b_upper_bound`

Solved: stated here without proof.

> An upper bound, proven by Uffe Haagerup in [Haa87].

```lean
theorem c10b_upper_bound : C10b < 1.40491
```

Category `research solved`; AMS [42 Harmonic analysis on Euclidean spaces](../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/OptimizationConstants/10b.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean#L150).

## `Constant10b.c10b_eq`

Open: stated without proof.

> What is the exact value of the complex Grothendieck constant?

```lean
theorem c10b_eq : C10b = c10b_eq.answer
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/OptimizationConstants/10b.lean, line 157](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean#L157).

## `Constant10b.c10b_eq_haagerup`

Open: stated without proof.

> The conjecture that the complex Grothendieck Constant equals `1/(∫_0^(π/2) (cos^2 θ)/√(1+sin^2 θ) dθ) ≈ 1.40458`.
>
> This was proposed as "sensible candidate" by Haagerup in [Haa87].

```lean
theorem c10b_eq_haagerup : C10b = haagerup_c10b_candidate
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/OptimizationConstants/10b.lean, line 174](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean#L174).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OptimizationConstants/10b.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/10b.lean)
- [Tao's optimization constant 10b](https://teorth.github.io/optimizationproblems/constants/10b.html)
