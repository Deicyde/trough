---
declaration: theorem
origin: cited
lean: LiebThirring3DConjecture.lieb_thirring_3d_conjecture
statement: formalized
---

# The three-dimensional Lieb--Thirring conjecture

> Let $\psi_1,\ldots,\psi_N$ be $L^2$-orthonormal functions on $\mathbb{R}^3$, and write
> $\rho = \sum_j |\psi_j|^2$ for their total density. The dual form of the Lieb--Thirring inequality
> bounds the kinetic energy from below by a multiple of $\int \rho^{5/3}$. The three-dimensional
> Lieb--Thirring conjecture asserts that the optimal constant is the semiclassical Thomas--Fermi
> constant
>
> $$K_3^{\mathrm{cl}} = \frac{3}{5}(6\pi^2)^{2/3}.$$
>
> This constant is dual to the semiclassical eigenvalue constant $L_{1,3}^{\mathrm{cl}} = 1/(15\pi^2)$.
>
> Lieb and Thirring proved the inequality with a non-optimal constant. Frank, Hundertmark, Jex and
> Nam proved that the optimal eigenvalue constant is at most $1.456$ times the semiclassical
> constant. Read and Schulz improved the ratio to $2/\sqrt{3}$. The sharp ratio $1$, recorded as
> AIM Problem \#018, remains open.
>
> *References:*
> - [LT76] E. H. Lieb and W. E. Thirring, *Inequalities for the moments of the eigenvalues of the
>   Schrödinger Hamiltonian and their relation to Sobolev inequalities*, Studies in Mathematical
>   Physics, Princeton University Press, 1976, 269–303.
> - [FHJN21] R. L. Frank, D. Hundertmark, M. Jex and P. T. Nam, *The Lieb--Thirring inequality
>   revisited*, J. Eur. Math. Soc. **23** (2021), 2583–2600.
> - [RS26] L. Read and M. R. Schulz, *The sharp one-dimensional Lieb--Thirring inequality for the
>   sum of eigenvalues*, arXiv:2609.10478, 2026.
> - [AIM] AIM Problem \#018, *Semiclassical constant for the eigenvalue sum in three dimensions*.
>
> *AMS classification:* 35P15, 81Q10.

*Quoted from [FormalConjectures/Paper/LiebThirring3DConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/LiebThirring3DConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `LiebThirring3DConjecture.lieb_thirring_3d_conjecture`

Open: stated without proof.

> The three-dimensional Lieb--Thirring conjecture. For every $L^2$-orthonormal family of smooth
> compactly supported functions on $\mathbb{R}^3$,
> $K_3^{\mathrm{cl}} \int \rho^{5/3} \le T(\psi)$.

```lean
theorem lieb_thirring_3d_conjecture :
    ∀ (N : ℕ) (ψ : Fin N → EuclideanSpace ℝ (Fin 3) → ℂ),
      (∀ i, ContDiff ℝ ⊤ (ψ i) ∧ HasCompactSupport (ψ i)) →
        IsL2Orthonormal ψ →
          thomasFermiConstant3D * ∫ x, totalDensity ψ x ^ ((5 : ℝ) / 3) ≤
            kineticEnergy ψ
```

Category `research open`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md). Declared in [FormalConjectures/Paper/LiebThirring3DConjecture.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/LiebThirring3DConjecture.lean#L134).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/LiebThirring3DConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/LiebThirring3DConjecture.lean)
