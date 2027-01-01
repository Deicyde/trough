---
declaration: theorem
origin: cited
lean: CrouzeixConjecture.crouzeix_conjecture, CrouzeixConjecture.crouzeix_conjecture.variants.crouzeix_palencia, CrouzeixConjecture.crouzeix_conjecture.variants.crouzeix, CrouzeixConjecture.crouzeix_conjecture.variants.two_by_two
statement: formalized
---

# Crouzeix's conjecture

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Crouzeix%27s_conjecture)
> * [LS26] Lorist, E. and Schwenninger, F. L. (2026). "A solution to Crouzeix’s conjecture."
>   [arXiv:2608.03841v2](https://arxiv.org/abs/2608.03841v2).
> * [Cr04] Crouzeix, M. (2004). "Bounds for analytical functions of matrices."
>   *Integral Equations Operator Theory* 48, pp. 461--477.
> * [Cr07] Crouzeix, M. (2007). "Numerical range and functional calculus in Hilbert space."
>   *J. Funct. Anal.* 244, pp. 668--690.
> * [CP17] Crouzeix, M. and Palencia, C. (2017). "The numerical range is a $(1+\sqrt{2})$-spectral
>   set." *SIAM J. Matrix Anal. Appl.* 38, pp. 649--655.

*Quoted from [FormalConjectures/Wikipedia/CrouzeixConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CrouzeixConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 solved. It also has 1 test statement and 2 API statements, counted here but not shown.

## `CrouzeixConjecture.crouzeix_conjecture`

Solved: stated here without proof.

> **Crouzeix's conjecture (2004).**
>
> For every complex square matrix `T` (viewed as an operator on `ℂⁿ`) and every polynomial `p`,
>
> $$\|p(T)\| \le 2 \sup_{z \in W(T)} |p(z)|,$$
>
> where `W(T)` is the numerical range of `T` and the left-hand side is the operator norm.
> Crouzeix [Cr07] proved the inequality with constant `11.08`; Crouzeix and Palencia [CP17]
> improved this to `1 + √2`. Lorist and Schwenninger [LS26, Theorem 3] proved the bound with constant $2$.
> The constant $2$ is optimal (see `variants.sharp`).

```lean
theorem crouzeix_conjecture {n : ℕ}
    (T : EuclideanSpace ℂ (Fin n) →L[ℂ] EuclideanSpace ℂ (Fin n)) (p : ℂ[X]) :
    ‖aeval T p‖ ≤ 2 * sSup ((fun z => ‖p.eval z‖) '' numericalRange T)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Wikipedia/CrouzeixConjecture.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CrouzeixConjecture.lean#L58).

## `CrouzeixConjecture.crouzeix_conjecture.variants.crouzeix_palencia`

Solved: stated here without proof.

> **Crouzeix–Palencia (2017): the numerical range is a `(1 + √2)`-spectral set.**
>
> For every operator `T` on `ℂⁿ` and every polynomial `p`,
>
> $$\|p(T)\| \le (1 + \sqrt{2}) \sup_{z \in W(T)} |p(z)|.$$
>
> *Reference:* [CP17].

```lean
theorem crouzeix_conjecture.variants.crouzeix_palencia {n : ℕ}
    (T : EuclideanSpace ℂ (Fin n) →L[ℂ] EuclideanSpace ℂ (Fin n)) (p : ℂ[X]) :
    ‖aeval T p‖ ≤ (1 + Real.sqrt 2) * sSup ((fun z => ‖p.eval z‖) '' numericalRange T)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Wikipedia/CrouzeixConjecture.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CrouzeixConjecture.lean#L72).

## `CrouzeixConjecture.crouzeix_conjecture.variants.crouzeix`

Solved: stated here without proof.

> **Crouzeix (2007): the numerical range is a `11.08`-spectral set.**
>
> For every operator `T` on `ℂⁿ` and every polynomial `p`,
>
> $$\|p(T)\| \le 11.08 \sup_{z \in W(T)} |p(z)|.$$
>
> *Reference:* [Cr07].

```lean
theorem crouzeix_conjecture.variants.crouzeix {n : ℕ}
    (T : EuclideanSpace ℂ (Fin n) →L[ℂ] EuclideanSpace ℂ (Fin n)) (p : ℂ[X]) :
    ‖aeval T p‖ ≤ 11.08 * sSup ((fun z => ‖p.eval z‖) '' numericalRange T)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Wikipedia/CrouzeixConjecture.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CrouzeixConjecture.lean#L86).

## `CrouzeixConjecture.crouzeix_conjecture.variants.two_by_two`

Solved: stated here without proof.

> **The `2 × 2` case (Crouzeix 2004).**
>
> Crouzeix's conjecture holds for `2 × 2` matrices: for every operator `T` on `ℂ²` and every
> polynomial `p`, $\|p(T)\| \le 2 \sup_{z \in W(T)} |p(z)|$.
>
> *Reference:* [Cr04].

```lean
theorem crouzeix_conjecture.variants.two_by_two
    (T : EuclideanSpace ℂ (Fin 2) →L[ℂ] EuclideanSpace ℂ (Fin 2)) (p : ℂ[X]) :
    ‖aeval T p‖ ≤ 2 * sSup ((fun z => ‖p.eval z‖) '' numericalRange T)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Wikipedia/CrouzeixConjecture.lean, line 100](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CrouzeixConjecture.lean#L100).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/CrouzeixConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CrouzeixConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Crouzeix%27s_conjecture)
