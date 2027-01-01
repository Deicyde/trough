---
declaration: theorem
origin: cited
lean: GoldwasserKilian.goldwasser_kilian_short_intervals
statement: formalized
---

# Primes in short intervals and the Goldwasser--Kilian primality proving algorithm

> The Goldwasser--Kilian elliptic curve primality proving (ECPP) algorithm picks random elliptic
> curves over $\mathbb{Z}/N\mathbb{Z}$ and needs the group order to be a small factor times a large
> prime. Their Conjecture 1, on primes in short intervals, implies that the algorithm terminates
> in expected polynomial time on every prime input.
>
> * If there are constants $c_1, c_2 > 0$ with
>   $\pi(x + \sqrt{x}) - \pi(x) \ge c_2 \sqrt{x} / \log^{c_1} x$ for large $x$, then the algorithm
>   terminates in expected polynomial time on every prime input.
>
> *References:*
> - [Wikipedia: Elliptic curve primality](https://en.wikipedia.org/wiki/Elliptic_curve_primality),
>   section "Complexity and running times".
> - S. Goldwasser and J. Kilian, *Primality testing using elliptic curves*, J. ACM **46** (1999),
>   no. 4, 450–472, https://doi.org/10.1145/320211.320213.
>   The results first appeared in *Proceedings of the 18th Annual ACM Symposium on Theory of
>   Computing* (STOC 1986), ACM, New York, pp. 316–329.

*Quoted from [FormalConjectures/Wikipedia/GoldwasserKilianConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldwasserKilianConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `GoldwasserKilian.goldwasser_kilian_short_intervals`

Open: stated without proof.

> **Goldwasser--Kilian conjecture on primes in short intervals.**
> There are constants $c_1, c_2 > 0$ such that for all sufficiently large $x$,
> $\pi(x + \sqrt{x}) - \pi(x) \ge c_2 \sqrt{x} / \log^{c_1} x$, where $\pi(x)$ is the number of
> primes smaller than $x$.

```lean
theorem goldwasser_kilian_short_intervals :
    ∃ c₁ c₂ : ℝ, 0 < c₁ ∧ 0 < c₂ ∧ ∀ᶠ x : ℝ in atTop,
      c₂ * Real.sqrt x / Real.log x ^ c₁ ≤
        {p : ℕ | p.Prime ∧ x ≤ p ∧ (p : ℝ) < x + Real.sqrt x}.ncard
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldwasserKilianConjecture.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldwasserKilianConjecture.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GoldwasserKilianConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldwasserKilianConjecture.lean)
- [Wikipedia: Elliptic curve primality](https://en.wikipedia.org/wiki/Elliptic_curve_primality)
