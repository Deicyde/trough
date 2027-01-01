---
declaration: theorem
origin: cited
lean: BellPrimes.infinite_bell_primes
statement: formalized
---

# Bell primes

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Bell_number#Bell_primes)
> * [OEIS A051131](https://oeis.org/A051131)

*Quoted from [FormalConjectures/Wikipedia/BellPrimes.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BellPrimes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `BellPrimes.infinite_bell_primes`

Open: stated without proof.

> Are there infinitely many Bell numbers $B_n$ that are prime?

```lean
theorem infinite_bell_primes : {n : ℕ | (Nat.bell n).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BellPrimes.lean, line 34](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BellPrimes.lean#L34).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/BellPrimes.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BellPrimes.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Bell_number#Bell_primes)
