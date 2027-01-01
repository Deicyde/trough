---
declaration: theorem
origin: cited
lean: OeisA103311.a_abs_eq_fib
statement: formalized
proof: formalized
---

# A transform of the Fibonacci numbers

> The sequence $a(n)$ satisfies the linear recurrence relation:
>
> $$a(n) = 3a(n-1) - 4a(n-2) + 2a(n-3) - a(n-4)$$
>
> with initial terms $a(0)=0, a(1)=1, a(2)=1, a(3)=0$.
> The sequence takes values in $\mathbb{Z}$.
>
> *References:*
> - [A103311](https://oeis.org/A103311)
> - [arxiv/2605.22763](https://arxiv.org/abs/2605.22763) *Advancing Mathematics Research with AI-Driven Formal Proof Search* by George Tsoukalas et al.

*Quoted from [FormalConjectures/OEIS/103311.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103311.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA103311.a_abs_eq_fib`

Proved here.

> Conjecture: all elements in absolute value are Fibonacci numbers.
>
> The proof groups five successive terms into a block with alternating sign.
> See [Tsoukalas et al.](https://arxiv.org/abs/2605.22763) and the
> [earlier Lean proof](https://github.com/mo271/formal-conjectures/blob/a32396489dcb8f86c3549b93aa358ac6a10a3a1f/FormalConjectures/OEIS/103311.wip.lean#L218)

```lean
theorem a_abs_eq_fib (n : ℕ) : ∃ m : ℕ, Int.natAbs (a n) = Nat.fib m
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/103311.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103311.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/103311.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/103311.lean)
- [A103311](https://oeis.org/A103311)
