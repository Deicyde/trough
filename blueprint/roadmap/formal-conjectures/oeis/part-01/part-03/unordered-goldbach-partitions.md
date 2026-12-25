---
declaration: theorem
origin: cited
lean: OeisA45917.every_count_occurs
statement: formalized
---

# Unordered Goldbach partitions

> For each positive integer $n$, the sequence $a(n)$ counts the unordered representations of $2n$
> as a sum of two primes. Equal summands are allowed.
>
> *References:*
> - [A045917](https://oeis.org/A045917)
> - [A023036](https://oeis.org/A023036)

*Quoted from [FormalConjectures/OEIS/45917.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/45917.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OeisA45917.every_count_occurs`

Open: stated without proof.

> "Conjecture: For all m >= 0, there exists at least one possible value of n such that a(n) = m."
> - Ahmad J. Masad, January 6, 2018, [A045917](https://oeis.org/A045917).

```lean
theorem every_count_occurs : ∀ m : ℕ, ∃ n ≥ 1, a n = m
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/45917.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/45917.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/45917.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/45917.lean)
- [A045917](https://oeis.org/A045917)
