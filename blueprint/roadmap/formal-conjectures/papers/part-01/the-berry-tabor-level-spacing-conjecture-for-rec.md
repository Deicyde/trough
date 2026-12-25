---
declaration: theorem
origin: cited
lean: BerryTaborLevelSpacing.berry_tabor_level_spacing_conjecture
statement: formalized
---

# The Berry–Tabor level-spacing conjecture for rectangular billiards

> Berry and Tabor conjectured that the local eigenvalue statistics of a generic classically
> integrable quantum system agree with those of a Poisson point process. For the Dirichlet
> Laplacian on the rectangle $[0,1] \times [0,\alpha^{-1/2}]$, the eigenvalues are
> $\pi^2(m^2 + \alpha n^2)$ with $m,n \ge 1$. Weyl's law says that the number of such values up to
> $T$ is asymptotic to $\frac{\pi}{4\sqrt{\alpha}} T$. The unfolded spectrum
> $\xi_0(\alpha) \le \xi_1(\alpha) \le \cdots$ is the ordered multiset of values
> $\frac{\pi}{4\sqrt{\alpha}}(m^2 + \alpha n^2)$, and has mean spacing $1$.
>
> The nearest-neighbour spacing distribution is the empirical law of
> $\xi_{j+1}(\alpha) - \xi_j(\alpha)$. The conjecture asserts that for Lebesgue-almost every
> $\alpha > 0$ this distribution converges to the exponential law $1 - e^{-s}$.
>
> The square case $\alpha = 1$ is excluded by the almost-everywhere quantifier: its spacings do not
> converge to the exponential law. Pair correlation is known for almost every $\alpha$ by Sarnak,
> and for explicit Diophantine ratios by Eskin, Margulis and Mozes. Kim, Marklof and Welsh proved
> the pair-correlation form in dimension $3$ under a Diophantine hypothesis. The nearest-neighbour
> spacing law remains open in dimension $2$.
>
> *References:*
> - [BT77] M. V. Berry and M. Tabor, *Level clustering in the regular spectrum*, Proc. Roy. Soc.
>   London Ser. A 356 (1977), 375–394.
> - [Sa97] P. Sarnak, *Values at integers of binary quadratic forms*, Harmonic analysis and number
>   theory (Montreal, 1996), CMS Conf. Proc. 21 (1997), 181–203.
> - [EMM05] A. Eskin, G. Margulis and S. Mozes, *Quadratic forms of signature $(2,2)$ and eigenvalue
>   spacings on rectangular 2-tori*, Ann. of Math. 161 (2005), 679–725.
> - [Ma00] J. Marklof, *The Berry–Tabor conjecture*, European Congress of Mathematics, Vol. II
>   (Barcelona, 2000), 421–427.
> - [KMW26] W. Kim, J. Marklof and M. Welsh, *Values of ternary quadratic forms at integers and the
>   Berry–Tabor conjecture for 3-tori*, Invent. Math. (2026). arXiv:2601.03209.

*Quoted from [FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 12 API statements, counted here but not shown.

## `BerryTaborLevelSpacing.berry_tabor_level_spacing_conjecture`

Open: stated without proof.

> **Berry–Tabor level-spacing conjecture for rectangular billiards.**
> For Lebesgue-almost every $\alpha > 0$, the nearest-neighbour spacing distribution of the
> unfolded rectangular spectrum converges to the exponential law:
>
> $$\lim_{N\to\infty} F_\alpha(N,s) = 1 - e^{-s} \qquad (s \ge 0).$$

```lean
theorem berry_tabor_level_spacing_conjecture :
    ∀ᵐ α ∂(volume.restrict (Set.Ioi (0 : ℝ))),
      ∀ s : ℝ, 0 ≤ s →
        Tendsto (fun N : ℕ => levelSpacingCDF α N s) atTop (𝓝 (1 - Real.exp (-s)))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [81 Quantum theory](../../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean, line 324](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean#L324).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean)
