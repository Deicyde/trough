---
declaration: theorem
origin: cited
lean: Mathoverflow516938.mathoverflow_516938
statement: formalized
---

# Mathoverflow 516938: Deficient Ore harmonic numbers

> A positive integer $n$ is an Ore harmonic number if the harmonic mean of its positive divisors,
> $n\tau(n)/\sigma(n)$, is an integer. These are the numbers in OEIS A001599.
> The question is whether $1$ is the only deficient Ore harmonic number. Goto and Shibata raised
> this question as Problem 6 in their 2004 paper and showed that no counterexample has harmonic
> mean at most $300$.
>
> This is distinct from Ore's conjecture that $1$ is the only odd Ore harmonic number.
>
> *References:*
> - [mathoverflow/516938](https://mathoverflow.net/questions/516938).
> - Asked by Frédéric-Jean FICHEPAIN.
> - [GS04] T. Goto and S. Shibata, *All numbers whose positive divisors have integral harmonic
>   mean up to 300*, Math. Comp. 73 (2004), 475–491.

*Quoted from [FormalConjectures/Mathoverflow/516938.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516938.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow516938.mathoverflow_516938`

Open: stated without proof.

> Is every Ore harmonic number $n>1$ perfect or abundant, that is, does it satisfy
> $\sigma(n)\ge 2n$?

```lean
theorem mathoverflow_516938 :
    ∀ n : ℕ, 1 < n → OeisA1599.A n → 2 * n ≤ ∑ d ∈ n.divisors, d
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516938.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516938.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516938.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516938.lean)
- [mathoverflow/516938](https://mathoverflow.net/questions/516938)
