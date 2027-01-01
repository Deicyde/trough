---
declaration: theorem
origin: cited
lean: FourierRestrictionConjecture.fourier_restriction_conjecture, FourierRestrictionConjecture.fourier_restriction_conjecture.variants.dim_three_linfty
statement: formalized
---

# Stein's Fourier restriction conjecture

> The **Fourier restriction conjecture** for the paraboloid, proposed by Elias M. Stein in the late
> 1960s [St79], is one of the central open problems in Euclidean harmonic analysis.
>
> In its dual (extension) formulation, let $n \ge 2$ and let $B^{n-1} \subset \mathbb{R}^{n-1}$ be
> the open unit ball. The Fourier extension operator associated to the truncated paraboloid
> $\mathbb{P}^{n-1} = \{(\xi, |\xi|^2) : \xi \in B^{n-1}\} \subset \mathbb{R}^n$ is defined for
> integrable $f : B^{n-1} \to \mathbb{C}$ by
>
> $$(E f)(x, t) = \int_{B^{n-1}} f(\xi)\, e^{2\pi i (x \cdot \xi + t |\xi|^2)}\, d\xi,
>   \qquad (x, t) \in \mathbb{R}^{n-1} \times \mathbb{R}.$$
>
> The conjecture asserts that for all $1 \le p \le \infty$ and $q < \infty$ satisfying the
> necessary scaling and Knapp-example conditions
>
> $$q > \frac{2n}{n-1} \qquad \text{and} \qquad
>   \frac{n+1}{q} \le (n-1)\left(1 - \frac{1}{p}\right),$$
>
> there exists a constant $C = C(n, p, q) < \infty$ such that
>
> $$\|E f\|_{L^q(\mathbb{R}^{n-1} \times \mathbb{R})} \le C \|f\|_{L^p(B^{n-1})}.$$
>
> ## Known results
> - In dimension $n = 2$, the conjecture was proved by Fefferman [Fe70] and Zygmund [Zy74].
> - For $p = 2$ and $q \ge \frac{2(n+1)}{n-1}$ in all dimensions $n \ge 2$, the estimate is the
>   Tomas–Stein theorem [To75].
> - For all $n \ge 3$, the full conjecture remains open, despite major partial progress via
>   bilinear, multilinear, and polynomial partitioning methods [Ta04].
>
> ## References
> * [Fe70] C. Fefferman, *Inequalities for strongly singular convolution operators*,
>   Acta Math. 124 (1970), 9–36.
> * [Zy74] A. Zygmund, *On Fourier coefficients and transforms of functions of two variables*,
>   Studia Math. 50 (1974), 189–201.
> * [To75] P. A. Tomas, *A restriction theorem for the Fourier transform*,
>   Bull. Amer. Math. Soc. 81 (1975), 477–478.
> * [St79] E. M. Stein, *Some problems in harmonic analysis*,
>   Harmonic analysis in Euclidean spaces (Proc. Sympos. Pure Math., Williams Coll., 1978),
>   Part 1, Proc. Sympos. Pure Math. 35, Amer. Math. Soc. (1979), 3–20.
> * [Ta04] T. Tao, *Some recent progress on the restriction conjecture*,
>   Fourier analysis and convexity, Appl. Numer. Harmon. Anal., Birkhäuser (2004), 217–243,
>   [arXiv:math/0311181](https://arxiv.org/abs/math/0311181).

*Quoted from [FormalConjectures/Paper/FourierRestrictionConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FourierRestrictionConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements and 3 API statements, counted here but not shown.

## `FourierRestrictionConjecture.fourier_restriction_conjecture`

Open: stated without proof.

> **Stein's Fourier restriction conjecture** (extension form for the paraboloid) [St79][Ta04]:
> for every dimension $n \ge 3$, every $p \in [1, \infty]$, and every finite $q$ satisfying
>
> $$q > \frac{2n}{n - 1} \qquad \text{and} \qquad
>   \frac{n + 1}{q} \le (n - 1)\left(1 - \frac{1}{p}\right),$$
>
> there exists a constant $C < \infty$ such that
>
> $$\|E f\|_{L^q(\mathbb{R}^{n-1} \times \mathbb{R})} \le C \|f\|_{L^p(B^{n-1})}$$
>
> for every integrable $f : B^{n-1} \to \mathbb{C}$.

```lean
theorem fourier_restriction_conjecture (n : ℕ) (hn : 3 ≤ n) (p : ℝ≥0∞) (hp : 1 ≤ p)
    (q : ℝ) (hq : (2 * n : ℝ) / (n - 1 : ℝ) < q)
    (hpq : (n + 1 : ℝ) / q ≤ (n - 1 : ℝ) * (1 - p⁻¹.toReal)) :
    ∃ C : NNReal, ∀ f : EuclideanSpace ℝ (Fin (n - 1)) → ℂ,
      IntegrableOn f (Metric.ball 0 1) →
      eLpNorm (fun z : EuclideanSpace ℝ (Fin (n - 1)) × ℝ => paraboloidExtension f z.1 z.2)
          (ENNReal.ofReal q) volume ≤
        (C : ℝ≥0∞) * eLpNorm f p (volume.restrict (Metric.ball 0 1))
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Paper/FourierRestrictionConjecture.lean, line 159](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FourierRestrictionConjecture.lean#L159).

## `FourierRestrictionConjecture.fourier_restriction_conjecture.variants.dim_three_linfty`

Open: stated without proof.

> The three-dimensional $L^\infty \to L^q$ case of Stein's Fourier restriction conjecture:
> for every $q > 3$, there exists $C < \infty$ such that
> $\|E f\|_{L^q(\mathbb{R}^2 \times \mathbb{R})} \le C \|f\|_{L^\infty(B^2)}$
> for all integrable $f : B^2 \to \mathbb{C}$.

```lean
theorem fourier_restriction_conjecture.variants.dim_three_linfty (q : ℝ) (hq : 3 < q) :
    ∃ C : NNReal, ∀ f : EuclideanSpace ℝ (Fin 2) → ℂ,
      IntegrableOn f (Metric.ball 0 1) →
      eLpNorm (fun z : EuclideanSpace ℝ (Fin 2) × ℝ => paraboloidExtension f z.1 z.2)
          (ENNReal.ofReal q) volume ≤
        (C : ℝ≥0∞) * eLpNorm f ⊤ (volume.restrict (Metric.ball 0 1))
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Paper/FourierRestrictionConjecture.lean, line 174](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FourierRestrictionConjecture.lean#L174).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/FourierRestrictionConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FourierRestrictionConjecture.lean)
- [arXiv:math/0311181](https://arxiv.org/abs/math/0311181)
