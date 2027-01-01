---
declaration: theorem
origin: cited
lean: Mathoverflow508562.mathoverflow_508562
statement: formalized
---

# Mathoverflow 508562: Parity of Euler quotients of factors of Wagstaff numbers

> For odd natural $n$, define the Euler quotient
>
> $$E(n) = \frac{(2^{\varphi(n)} - 1) \bmod n^2}{n}.$$
>
> For an odd prime $p$, the Wagstaff number is $W(p) = (2^p + 1)/3$.
> The question asks whether, for every odd prime $p$, there is a prime factor $q$ of $W(p)$
> such that $E(q)$ is odd.
>
> *References:*
> - [mathoverflow/508562](https://mathoverflow.net/questions/508562).
> - Asked by [*joro*](https://mathoverflow.net/users/12481/joro).

*Quoted from [FormalConjectures/Mathoverflow/508562.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508562.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow508562.mathoverflow_508562`

Open: stated without proof.

> Does the Wagstaff number of every odd prime have a prime factor whose Euler quotient
> is odd?

```lean
theorem mathoverflow_508562 :
    ∀ p : ℕ, p.Prime → Odd p →
      ∃ q : ℕ, q.Prime ∧ q ∣ wagstaff p ∧ Odd (eulerQuotient q)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/508562.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508562.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/508562.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508562.lean)
- [mathoverflow/508562](https://mathoverflow.net/questions/508562)
