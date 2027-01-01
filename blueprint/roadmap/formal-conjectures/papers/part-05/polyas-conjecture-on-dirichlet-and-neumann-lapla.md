---
declaration: theorem
origin: cited
lean: PolyaEigenvalueConjecture.polya_eigenvalue_conjecture, PolyaEigenvalueConjecture.polya_eigenvalue_conjecture.variants.neumann
statement: formalized
---

# Pólya's conjecture on Dirichlet and Neumann Laplacian eigenvalues

> Let $\Omega \subset \mathbb{R}^d$ ($d \ge 1$) be a bounded nonempty open set, let
> $0 < \lambda_1(\Omega) \le \lambda_2(\Omega) \le \cdots$ be the eigenvalues of the Dirichlet
> Laplacian $-\Delta$ on $\Omega$, and let
> $0 = \mu_0(\Omega) \le \mu_1(\Omega) \le \cdots$ be the eigenvalues of the Neumann Laplacian
> $-\Delta$ on $\Omega$, counted with multiplicity and characterized variationally via the
> Courant–Fischer–Weyl min-max principle.
>
> **Pólya's conjecture** [Po54, Po61; FLPS23, Remark 1.1, eq. (1.7)] asserts that for every
> $k \ge 1$ (Dirichlet) and every $k \ge 0$ (Neumann),
>
> $$\mu_k(\Omega) \le \frac{4\pi^2}{(\omega_d \cdot |\Omega|)^{2/d}} \, k^{2/d}
>   \le \lambda_k(\Omega),$$
>
> where $\omega_d = \operatorname{vol}(B_d(0, 1))$ is the volume of the $d$-dimensional unit ball
> and $|\Omega|$ is the Lebesgue measure of $\Omega$.
>
> Pólya [Po61] proved the Dirichlet conjecture for tiling domains, and proved the Neumann
> conjecture for tiling domains under additional tiling assumptions that Kellner later removed
> (see [FLPS23, Section 1]), and
> Filonov–Levitin–Polterovich–Sher [FLPS23] proved the Dirichlet conjecture for all Euclidean balls
> and the Neumann conjecture for the disk. The Neumann conjecture for higher-dimensional balls was
> proved independently in [FLPS26] and [Li26]. Both inequalities remain open for general domains in
> dimension $d \ge 2$.
>
> The Neumann eigenvalues are defined via the shared Rayleigh–Ritz min-max construction
> `Spectral.neumannEigenvalue` on smooth functions on $\mathbb{R}^d$. For a bounded domain with
> Lipschitz boundary (captured by `Spectral.HasLipschitzBoundary`), restrictions of globally smooth
> functions are dense in $H^1(\Omega)$, so this agrees with the usual $H^1$ Neumann spectrum. This
> density can fail without boundary regularity, for example on a domain with an interior slit, so
> the Neumann statement assumes a Lipschitz boundary.
>
> *References:*
> * [FLPS23] N. Filonov, M. Levitin, I. Polterovich, and D. A. Sher, *Pólya's conjecture for
>   Euclidean balls*, Invent. Math. 234 (2023), 129–169, Remark 1.1, eq. (1.7),
>   [doi:10.1007/s00222-023-01198-1](https://doi.org/10.1007/s00222-023-01198-1).
> * [Po54] G. Pólya, *Mathematics and Plausible Reasoning*, Princeton University Press (1954).
> * [Po61] G. Pólya, *On the eigenvalues of vibrating membranes*, Proc. London Math. Soc. (3) 11
>   (1961), 419–433.
> * [FLPS26] N. Filonov, M. Levitin, I. Polterovich, and D. A. Sher, *Pólya's conjecture for
>   higher-dimensional Neumann balls*, arXiv:2607.29305, 2026.
> * [Li26] Y. Li, *Pólya's conjecture for the Neumann eigenvalues on Euclidean balls*,
>   arXiv:2607.25958, 2026.

*Quoted from [FormalConjectures/Paper/PolyaEigenvalueConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolyaEigenvalueConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements and 2 API statements, counted here but not shown.

## `PolyaEigenvalueConjecture.polya_eigenvalue_conjecture`

Open: stated without proof.

> **Pólya's Conjecture — Dirichlet case** [Po54; FLPS23, Remark 1.1, eq. (1.7)].
> For every dimension $d \ge 1$, every bounded nonempty open set $\Omega \subset \mathbb{R}^d$, and
> every $k \ge 1$,
>
> $$\lambda_k(\Omega) \ge \frac{4\pi^2}{(\omega_d \cdot |\Omega|)^{2/d}} \, k^{2/d}.$$

```lean
theorem polya_eigenvalue_conjecture {d : ℕ} (hd : 1 ≤ d)
    (Ω : Set (EuclideanSpace ℝ (Fin d))) (hopen : IsOpen Ω) (hbdd : Bornology.IsBounded Ω)
    (hne : Ω.Nonempty) (k : ℕ) (hk : 1 ≤ k) :
    polyaBound Ω k ≤ dirichletEigenvalue Ω k
```

Category `research open`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [58 Global analysis, analysis on manifolds](../../by-subject/part-02/58-global-analysis-analysis-on-manifolds/README.md). Declared in [FormalConjectures/Paper/PolyaEigenvalueConjecture.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolyaEigenvalueConjecture.lean#L162).

## `PolyaEigenvalueConjecture.polya_eigenvalue_conjecture.variants.neumann`

Open: stated without proof.

> **Pólya's Conjecture — Neumann case** [Po61; FLPS23, Remark 1.1, eq. (1.7)].
> For every dimension $d \ge 1$, every bounded nonempty open set $\Omega \subset \mathbb{R}^d$ with
> Lipschitz boundary, and every $k \ge 0$,
>
> $$\mu_k(\Omega) \le \frac{4\pi^2}{(\omega_d \cdot |\Omega|)^{2/d}} \, k^{2/d}.$$

```lean
theorem polya_eigenvalue_conjecture.variants.neumann {d : ℕ} (hd : 1 ≤ d)
    (Ω : Set (EuclideanSpace ℝ (Fin d))) (hopen : IsOpen Ω) (hbdd : Bornology.IsBounded Ω)
    (hne : Ω.Nonempty) (hlip : HasLipschitzBoundary Ω) (k : ℕ) :
    neumannEigenvalue Ω k ≤ polyaBound Ω k
```

Category `research open`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [58 Global analysis, analysis on manifolds](../../by-subject/part-02/58-global-analysis-analysis-on-manifolds/README.md). Declared in [FormalConjectures/Paper/PolyaEigenvalueConjecture.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolyaEigenvalueConjecture.lean#L173).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/PolyaEigenvalueConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PolyaEigenvalueConjecture.lean)
- [doi:10.1007/s00222-023-01198-1](https://doi.org/10.1007/s00222-023-01198-1)
