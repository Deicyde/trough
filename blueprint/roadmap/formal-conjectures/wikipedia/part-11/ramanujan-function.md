---
declaration: theorem
origin: cited
lean: RamanujanTau.ramanujan_petersson, RamanujanTau.lehmer_ramanujan_tau, RamanujanTau.AtkinSerreConjecture.atkin_serre_conjecture
statement: formalized
---

# Ramanujan τ-function

> There are two conjectures related to the Ramanujan τ-function:
>
> - Ramanujan-Petersson conjecture: For every prime `p`, the absolute value of the
>   Ramanujan τ-function at `p` is bounded by `2 * p^(11/2)`.
> - Lehmer's conjecture: The Ramanujan τ-function is never zero for any positive integer `n`.
>
> *References:*
> - [Ramanujan-Petersson conjecture](https://en.wikipedia.org/wiki/Ramanujan%E2%80%93Petersson_conjecture)
> - [Lehmer's conjecture](https://en.wikipedia.org/wiki/Ramanujan_tau_function#Conjectures_on_the_tau_function)
>
> ## Atkin–Serre conjecture
>
> The Atkin–Serre conjecture gives a sharp asymptotic lower bound for the prime Fourier coefficients
> of non-CM cuspidal Hecke eigenforms of even weight $k \ge 4$. For the Ramanujan $\Delta$-function
> (weight $k = 12$, whose Fourier coefficients are the Ramanujan $\tau$-function `RamanujanTau.τ`),
> it states that for every $\varepsilon > 0$,
>
> $$|\tau(p)| \gg_\varepsilon p^{9/2 - \varepsilon}$$
>
> for all sufficiently large primes $p$.
>
> Together with Deligne's theorem ($|\tau(p)| \le 2 p^{11/2}$), this predicts that $|\tau(p)|$
> cannot be unusually small at primes; in particular, it implies that $\tau(p) \ne 0$ for all
> sufficiently large primes $p$ (an asymptotic prime case of Lehmer's conjecture).
>
> *References:*
> - J.-P. Serre, *Divisibilité de certaines fonctions arithmétiques*, Enseign. Math. (2) **22**
>   (1976), 227–260.
> - A. Gafni, J. Thorner, and P.-J. Wong, *Almost all primes satisfy the Atkin–Serre conjecture
>   and are not extremal*, Res. Number Theory **7** (2021), Paper No. 31,
>   [arXiv:2003.09026](https://arxiv.org/abs/2003.09026).

*Quoted from [FormalConjectures/Wikipedia/RamanujanTau.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RamanujanTau.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 6 test statements and 2 API statements, counted here but not shown.

## `RamanujanTau.ramanujan_petersson`

Solved: stated here without proof.

> The Ramanujan-Petersson conjecture: $|\tau(p)| \le 2 p^{11/2}$ for primes $p$.

```lean
theorem ramanujan_petersson : ∀ p : ℕ, Prime p → abs (τ p) ≤ 2 * (p : ℝ) ^ ((11 : ℝ) / 2)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/RamanujanTau.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RamanujanTau.lean#L104).

## `RamanujanTau.lehmer_ramanujan_tau`

Open: stated without proof.

> Lehmer's conjecture: $\tau(n) \ne 0$ for all $n > 0$.

```lean
theorem lehmer_ramanujan_tau : ∀ n > 0, τ n ≠ 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/RamanujanTau.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RamanujanTau.lean#L109).

## `RamanujanTau.AtkinSerreConjecture.atkin_serre_conjecture`

Open: stated without proof.

> The Atkin–Serre conjecture for the Ramanujan $\tau$-function: for every $\varepsilon > 0$,
> there exists a constant $C > 0$ such that $|\tau(p)| \ge C \cdot p^{9/2 - \varepsilon}$ for all
> sufficiently large primes $p$.

```lean
theorem atkin_serre_conjecture :
    ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧
      ∀ᶠ p : ℕ in atTop, p.Prime → C * (p : ℝ) ^ ((9 : ℝ) / 2 - ε) ≤ |(τ p : ℝ)|
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/RamanujanTau.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RamanujanTau.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/RamanujanTau.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RamanujanTau.lean)
- [Ramanujan-Petersson conjecture](https://en.wikipedia.org/wiki/Ramanujan%E2%80%93Petersson_conjecture)
