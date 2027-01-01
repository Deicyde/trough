---
declaration: theorem
origin: cited
lean: Mathoverflow499750.mathoverflow_499750
statement: formalized
---

# Mathoverflow 499750: Sums of the last two digits in a prime base

> Max Alekseyev conjectures that for every integer $k > 78$ there exists an odd prime $p$
> such that the sum of the last two digits of $k$ in base $p$ is at least $p$.
> The last digit is $k \bmod p$ and the preceding digit is $\lfloor k/p \rfloor \bmod p$;
> missing leading digits are taken to be zero.
> The conjecture would imply that the sequence of orders of Bernoulli polynomials whose derivative
> has integer coefficients is complete.
>
> *References:*
> - [mathoverflow/499750](https://mathoverflow.net/questions/499750).
> - Asked by [*Max Alekseyev*](https://mathoverflow.net/users/7076/max-alekseyev).
> - [OEIS A094960](https://oeis.org/A094960).

*Quoted from [FormalConjectures/Mathoverflow/499750.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/499750.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow499750.mathoverflow_499750`

Open: stated without proof.

> For every integer $k > 78$, there exists an odd prime $p$ such that the sum of the last
> two digits of $k$ in base $p$ is at least $p$.

```lean
theorem mathoverflow_499750 :
    ∀ k : ℕ, 78 < k →
      ∃ p : ℕ, p.Prime ∧ Odd p ∧ p ≤ k % p + (k / p) % p
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/499750.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/499750.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/499750.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/499750.lean)
- [mathoverflow/499750](https://mathoverflow.net/questions/499750)
