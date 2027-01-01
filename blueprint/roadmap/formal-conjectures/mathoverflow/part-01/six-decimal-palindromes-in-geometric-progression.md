---
declaration: theorem
origin: cited
lean: Mathoverflow111505.six_palindromes
statement: formalized
---

# Six decimal palindromes in geometric progression

> *References:*
> - [Douglas S. Stones, MathOverflow 111505](https://mathoverflow.net/questions/111505)

*Quoted from [FormalConjectures/Mathoverflow/111505.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/111505.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow111505.six_palindromes`

Open: stated without proof.

> Can six positive decimal palindromes form a geometric progression with an
> integer ratio at least two? The starting value is unrestricted apart from
> positivity. A ratio of eleven starting at one gives five such terms.

```lean
theorem six_palindromes :
    ∃ a n : ℕ, 0 < a ∧ 2 ≤ n ∧ ∀ i : ℕ, i ≤ 5 →
      Nat.digits 10 (a * n ^ i) = (Nat.digits 10 (a * n ^ i)).reverse
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/111505.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/111505.lean#L37).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/111505.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/111505.lean)
- [Douglas S. Stones, MathOverflow 111505](https://mathoverflow.net/questions/111505)
