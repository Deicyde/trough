---
declaration: theorem
origin: cited
lean: OeisA110.bell_not_perfect_power
statement: formalized
---

# Bell numbers

> The Bell number $B_n$ counts the partitions of a set of $n$ labeled elements into
> nonempty blocks. The empty set has one partition, so $B_0=1$.
>
> *References:*
> - [A000110](https://oeis.org/A000110)

*Quoted from [FormalConjectures/OEIS/110.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/110.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements and 1 API statement, counted here but not shown.

## `OeisA110.bell_not_perfect_power`

Open: stated without proof.

> "Conjecture: No a(n) has the form x^m with m > 1 and x > 1."

```lean
theorem bell_not_perfect_power : ∀ n : ℕ, ¬ Nat.IsPerfectPower (a n)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/110.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/110.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/110.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/110.lean)
- [A000110](https://oeis.org/A000110)
