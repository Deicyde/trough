---
declaration: theorem
origin: cited
lean: OeisA166.perfect_power
statement: formalized
---

# Derangement numbers

> The derangement number $a(n)$ counts permutations of $n$ elements with no fixed points.
> Its official indexing starts at zero.
>
> *References:*
> - [A000166](https://oeis.org/A000166)

*Quoted from [FormalConjectures/OEIS/166.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/166.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA166.perfect_power`

Open: stated without proof.

> "Conjecture: a(n) with n > 2 is a perfect power only for n = 4 with a(4) = 3^2."
> — Zhi-Wei Sun, January 9, 2025, [A000166](https://oeis.org/A000166).
>
> For $n>2$, the only perfect power among the derangement numbers is $a(4)=3^2$.

```lean
theorem perfect_power : ∀ n : ℕ, 2 < n → Nat.IsPerfectPower (a n) → n = 4
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/166.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/166.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/166.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/166.lean)
- [A000166](https://oeis.org/A000166)
