---
declaration: theorem
origin: cited
lean: MakowskiSchinzelConjecture.makowski_schinzel_conjecture
statement: formalized
---

# The Mąkowski–Schinzel conjecture

> Mąkowski and Schinzel conjectured that
>
> $$\sigma(\varphi(n)) \ge \frac{n}{2}$$
>
> for every positive integer $n$, where $\varphi$ is Euler's totient function and $\sigma$ is the
> sum-of-divisors function. Equality holds at $n = 2$.
>
> Ford proved the weaker bound $\sigma(\varphi(n)) > n / 39.4$. Pomerance verified the conjecture
> for all $n \le 10^{60}$ and for all $n$ whose largest prime factor is at most $10^6$. The general
> conjecture remains open.
>
> *References:*
> - [MaSc64] A. Mąkowski and A. Schinzel, *On the functions $\varphi(n)$ and $\sigma(n)$*,
>   Colloq. Math. **13** (1964), 95–99.
> - [Fo02] K. Ford, *An explicit sieve bound and small values of $\sigma(\varphi(m))$*,
>   Period. Math. Hungar. **43** (2002), 15–29.
> - [Po26] C. Pomerance, *A bound for the Mąkowski–Schinzel conjecture concerning the arithmetic
>   functions $\sigma$ and $\varphi$*, preprint, November 2026.

*Quoted from [FormalConjectures/Paper/MakowskiSchinzelConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MakowskiSchinzelConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 2 API statements, counted here but not shown.

## `MakowskiSchinzelConjecture.makowski_schinzel_conjecture`

Open: stated without proof.

> Mąkowski–Schinzel conjecture. For every positive integer `n`,
> `σ(φ(n)) ≥ n / 2`.

```lean
theorem makowski_schinzel_conjecture :
    ∀ n : ℕ, 1 ≤ n → n ≤ 2 * ArithmeticFunction.sigma 1 (Nat.totient n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/MakowskiSchinzelConjecture.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MakowskiSchinzelConjecture.lean#L130).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/MakowskiSchinzelConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MakowskiSchinzelConjecture.lean)
