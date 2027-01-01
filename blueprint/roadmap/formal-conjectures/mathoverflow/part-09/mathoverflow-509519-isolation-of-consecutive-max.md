---
declaration: theorem
origin: cited
lean: Mathoverflow509519.mathoverflow_509519
statement: formalized
---

# Mathoverflow 509519: Isolation of consecutive maximal prime gaps

> Let $p_0=2,p_1=3,\ldots$ be the primes and $g_n=p_{n+1}-p_n$. The gap $g_n$ is a record
> (maximal) gap if it is strictly larger than every earlier gap. The gaps starting at $p=2$ and
> $p=3$ are consecutive record gaps. Among the known maximal prime gaps, no other pair of
> consecutive record gaps has been found.
>
> *References:*
> - [mathoverflow/509519](https://mathoverflow.net/questions/509519).
> - Asked by [*Đào Thanh Oai*](https://mathoverflow.net/users/122662/%c4%90%c3%a0o-thanh-oai).
> - [OEIS A002386](https://oeis.org/A002386).

*Quoted from [FormalConjectures/Mathoverflow/509519.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509519.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow509519.mathoverflow_509519`

Open: stated without proof.

> Is it true that for every prime $p_n>3$, the gaps starting at $p_n$ and at the next prime
> $p_{n+1}$ are not both record gaps?

```lean
theorem mathoverflow_509519 :
    ∀ n : ℕ, 3 < Nat.nth Nat.Prime n →
      ¬ (MaximalPrimeGap.IsMaximalPrimeGapIndex n ∧
        MaximalPrimeGap.IsMaximalPrimeGapIndex (n + 1))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/509519.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509519.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/509519.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509519.lean)
- [mathoverflow/509519](https://mathoverflow.net/questions/509519)
