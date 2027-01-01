---
declaration: theorem
origin: cited
lean: SophieGermainDensity.sophie_germain_asymptotic
statement: formalized
---

# The density of Sophie Germain primes

> A prime $p$ is a *Sophie Germain prime* if $2p + 1$ is also prime. The prime $2p + 1$ is then a
> *safe prime*. Sophie Germain primes and safe primes have applications in public key cryptography and primality
> testing, so their density matters for how quickly such primes can be found.
>
> `Dickson.infinite_safe_primes` states that there are infinitely many Sophie Germain primes. This
> file states the Hardy--Littlewood type prediction for their number, which refines it:
> the number of Sophie Germain primes up to $x$ is asymptotic to $2 C_2\, x / (\log x)^2$, where
> $C_2 = \prod_{p > 2} \frac{p (p - 2)}{(p - 1)^2} \approx 0.660161$ is the twin prime constant.
>
> The source calls this a heuristic estimate. It is not a theorem, and the infinitude of Sophie
> Germain primes is itself open.
>
> *References:*
> - [Wikipedia: Safe and Sophie Germain primes](https://en.wikipedia.org/wiki/Safe_and_Sophie_Germain_primes),
>   section "Infinitude and density". It cites V. Shoup, *A Computational Introduction to Number
>   Theory and Algebra* (2009), Section 5.5.5, and P. Ribenboim, *Fermat's Last Theorem for
>   Amateurs* (1999), p. 141. Ribenboim's book was not consulted.
> - Victor Shoup, *A Computational Introduction to Number Theory and Algebra*, version 2,
>   §5.5.5, Conjecture 5.24, [PDF](https://www.shoup.net/ntb/ntb-v2_1.pdf#page=140).

*Quoted from [FormalConjectures/Wikipedia/SophieGermainDensity.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SophieGermainDensity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `SophieGermainDensity.sophie_germain_asymptotic`

Open: stated without proof.

> **Hardy--Littlewood type prediction for Sophie Germain primes.**
> The number of primes $p \le x$ such that $2p + 1$ is prime is asymptotic to
> $2 C_2\, x / (\log x)^2$, where $C_2$ is the twin prime constant.

```lean
theorem sophie_germain_asymptotic :
    (fun x : ℝ => ({p : ℕ | p.Prime ∧ (2 * p + 1).Prime ∧ (p : ℝ) ≤ x}.ncard : ℝ))
      ~[atTop] fun x : ℝ => 2 * twinPrimeConstant * x / Real.log x ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/SophieGermainDensity.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SophieGermainDensity.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SophieGermainDensity.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SophieGermainDensity.lean)
- [Wikipedia: Safe and Sophie Germain primes](https://en.wikipedia.org/wiki/Safe_and_Sophie_Germain_primes)
