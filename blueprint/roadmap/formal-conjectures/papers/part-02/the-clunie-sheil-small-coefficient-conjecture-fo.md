---
declaration: theorem
origin: cited
lean: ClunieSheilSmallConjecture.clunie_sheil_small_conjecture
statement: formalized
---

# The Clunie–Sheil-Small coefficient conjecture for harmonic univalent functions

> Let $\mathbb{D} = \{z \in \mathbb{C} : |z| < 1\}$ be the open unit disk. Every complex-valued
> harmonic function $f$ on $\mathbb{D}$ has a canonical decomposition $f = h + \overline{g}$,
> where $h$ and $g$ are holomorphic on $\mathbb{D}$ and $g(0) = 0$. The function $f$ is locally
> univalent and sense-preserving if and only if its Jacobian $J_f = |h'|^2 - |g'|^2 > 0$ on
> $\mathbb{D}$, i.e., $|g'(z)| < |h'(z)|$ for all $z \in \mathbb{D}$.
>
> The class $S_H^0$ consists of all sense-preserving harmonic univalent (injective) functions
> $f = h + \overline{g}$ on $\mathbb{D}$ normalized by
>
> $$h(0) = 0, \qquad h'(0) = 1, \qquad g(0) = 0, \qquad g'(0) = 0,$$
>
> with Taylor expansions $h(z) = z + \sum_{n=2}^{\infty} a_n z^n$ and
> $g(z) = \sum_{n=2}^{\infty} b_n z^n$.
>
> In their foundational paper [CS84], Clunie and Sheil-Small proposed the harmonic analogue of
> the Bieberbach conjecture: for every $f = h + \overline{g} \in S_H^0$ and every $n \ge 2$,
>
> $$|a_n| \le \frac{(2n + 1)(n + 1)}{6}, \qquad |b_n| \le \frac{(2n - 1)(n - 1)}{6},$$
>
> with equality attained for every $n \ge 2$ by the harmonic Koebe function $K_H \in S_H^0$.
> The conjecture has been proved for several subclasses (such as starlike, convex in one
> direction, and typically real harmonic mappings), but remains open in full generality for
> $S_H^0$ (even for $n = 2$).
>
> These individual bounds are still open. The original formulation in [CS84, §7.2] also
> conjectured the coefficient-difference inequality $||a_n| - |b_n|| \le n$ together with the
> bound on $|b_n|$, which together imply the bound on $|a_n|$. Das [Da26] disproved the
> coefficient-difference inequality by constructing a counterexample that nevertheless satisfies
> both individual bounds.
>
> *References:*
> - [CS84] J. Clunie and T. Sheil-Small, *Harmonic univalent functions*, Annales Academiae
>   Scientiarum Fennicae, Series A. I. Mathematica 9 (1984), 3–25,
>   [doi:10.5186/aasfm.1984.0905](https://dx.doi.org/10.5186/aasfm.1984.0905).
> - [Da26] S. Das, *A counterexample to the Clunie--Sheil-Small coefficient-difference conjecture
>   via quasiconformal maps*, 2026, [arXiv:2610.07770](https://arxiv.org/abs/2610.07770).
> - [Du04] Peter Duren, *Harmonic Mappings in the Plane*, Cambridge Tracts in Mathematics 156,
>   Cambridge University Press (2004).

*Quoted from [FormalConjectures/Paper/ClunieSheilSmallConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/ClunieSheilSmallConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements, counted here but not shown.

## `ClunieSheilSmallConjecture.clunie_sheil_small_conjecture`

Open: stated without proof.

> **The Clunie–Sheil-Small coefficient conjecture** ([CS84]; [Du04]):
>
> For every normalized sense-preserving harmonic univalent function $f = h + \overline{g} \in S_H^0$
> and every integer $n \ge 2$, the Taylor coefficients $a_n = h^{(n)}(0)/n!$ and
> $b_n = g^{(n)}(0)/n!$ satisfy
>
> $$|a_n| \le \frac{(2n + 1)(n + 1)}{6} \qquad \text{and} \qquad
>   |b_n| \le \frac{(2n - 1)(n - 1)}{6}.$$

```lean
theorem clunie_sheil_small_conjecture {h g : ℂ → ℂ}
    (hf : IsNormalizedHarmonicUnivalent h g) {n : ℕ} (hn : 2 ≤ n) :
    ‖Complex.coeff h n‖ ≤ ((2 * (n : ℝ) + 1) * ((n : ℝ) + 1)) / 6 ∧
    ‖Complex.coeff g n‖ ≤ ((2 * (n : ℝ) - 1) * ((n : ℝ) - 1)) / 6
```

Category `research open`; AMS [30 Functions of a complex variable](../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [31 Potential theory](../../by-subject/part-01/31-potential-theory/README.md). Declared in [FormalConjectures/Paper/ClunieSheilSmallConjecture.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/ClunieSheilSmallConjecture.lean#L92).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/ClunieSheilSmallConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/ClunieSheilSmallConjecture.lean)
- [doi:10.5186/aasfm.1984.0905](https://dx.doi.org/10.5186/aasfm.1984.0905)
