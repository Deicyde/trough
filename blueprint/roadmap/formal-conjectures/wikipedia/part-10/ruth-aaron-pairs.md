---
declaration: theorem
origin: cited
lean: RuthAaronPair.ruth_aaron_pairs_infinite, RuthAaronPair.ruth_aaron_pairs_infinite.variants.multiplicity
statement: formalized
---

# Ruth–Aaron pairs

> A **Ruth–Aaron pair** is a pair of consecutive integers $(n, n + 1)$ for which the sums of the
> prime factors are equal. There are two versions, depending on whether repeated prime factors are
> counted with multiplicity. Counting distinct prime factors, the first pairs are
> $(5, 6)$, $(24, 25)$, $(49, 50)$, $(77, 78)$ (`OEIS A006145`); counting with multiplicity, they are
> $(5, 6)$, $(8, 9)$, $(15, 16)$, $(77, 78)$ (`OEIS A039752`).
>
> Ruth–Aaron pairs have density zero (Erdős–Pomerance, 1978). Schinzel's hypothesis H would imply
> that there are infinitely many Ruth–Aaron pairs counted with multiplicity, but the infinitude of
> either kind of Ruth–Aaron pair is open.
>
> *References:*
> - [Wikipedia: Ruth–Aaron pair](https://en.wikipedia.org/wiki/Ruth%E2%80%93Aaron_pair)
> - [OEIS A006145](https://oeis.org/A006145)
> - [OEIS A039752](https://oeis.org/A039752)
> - C. Pomerance, *Ruth–Aaron numbers revisited*, Paul Erdős and his Mathematics (Budapest, 1999),
>   Bolyai Soc. Math. Stud. 11, 2002, 567–579.

*Quoted from [FormalConjectures/Wikipedia/RuthAaronPair.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RuthAaronPair.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 6 test statements, counted here but not shown.

## `RuthAaronPair.ruth_aaron_pairs_infinite`

Open: stated without proof.

> **Ruth–Aaron pairs (distinct prime factors).** Are there infinitely many $n$ such that $n$ and
> $n + 1$ have the same sum of distinct prime factors?

```lean
theorem ruth_aaron_pairs_infinite :
    {n : ℕ | 0 < n ∧ sumDistinctPrimeFactors n = sumDistinctPrimeFactors (n + 1)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/RuthAaronPair.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RuthAaronPair.lean#L58).

## `RuthAaronPair.ruth_aaron_pairs_infinite.variants.multiplicity`

Open: stated without proof.

> **Ruth–Aaron pairs (prime factors with multiplicity).** Are there infinitely many $n$ such that
> $n$ and $n + 1$ have the same sum of prime factors counted with multiplicity?

```lean
theorem ruth_aaron_pairs_infinite.variants.multiplicity :
    {n : ℕ | 0 < n ∧ sumPrimeFactors n = sumPrimeFactors (n + 1)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/RuthAaronPair.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RuthAaronPair.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/RuthAaronPair.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RuthAaronPair.lean)
- [Wikipedia: Ruth–Aaron pair](https://en.wikipedia.org/wiki/Ruth%E2%80%93Aaron_pair)
