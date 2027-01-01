---
declaration: theorem
origin: cited
lean: Mathoverflow519803.mathoverflow_519803
statement: formalized
---

# Mathoverflow 519803: An increasing greedy sequence of primes differing by powers of two

> Let $a(1)=2$, and for $n>1$ let $a(n)$ be the least prime $p>a(n-1)$ such that
> $p+2^{n-1}$ is also prime. This is OEIS A371065. The question is whether the sequence can be
> continued indefinitely.
>
> *References:*
> - [mathoverflow/519803](https://mathoverflow.net/questions/519803).
> - Asked by [*Ahmad Jamil Ahmad Masad*](https://mathoverflow.net/users/113991).
> - [OEIS A371065](https://oeis.org/A371065).

*Quoted from [FormalConjectures/Mathoverflow/519803.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519803.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow519803.mathoverflow_519803`

Open: stated without proof.

> Is OEIS A371065 infinite, that is, does the greedy construction continue for every index?

```lean
theorem mathoverflow_519803 : ∃ a : ℕ → ℕ, IsSequence a
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519803.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519803.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519803.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519803.lean)
- [mathoverflow/519803](https://mathoverflow.net/questions/519803)
