---
declaration: theorem
origin: cited
lean: Mathoverflow153426.mathoverflow_153426
statement: formalized
---

# Mathoverflow 153426

> Let $r > 1$ be a rational number that is not an integer. Does the sequence
> $\lfloor r \rfloor, \lfloor r^2 \rfloor, \lfloor r^3 \rfloor, \ldots$ always contain infinitely
> many primes?
>
> *References:*
> - [mathoverflow/153426](https://mathoverflow.net/questions/153426), asked by user
>   [*Joseph O'Rourke*](https://mathoverflow.net/users/6094/joseph-orourke).
> - [OEIS A067904](https://oeis.org/A067904): primes of the form $\lfloor (3/2)^k \rfloor$.

*Quoted from [FormalConjectures/Mathoverflow/153426.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/153426.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow153426.mathoverflow_153426`

Open: stated without proof.

> For every non-integral rational $r > 1$, are infinitely many of the numbers
> $\lfloor r^n \rfloor$, for $n \ge 1$, prime?

```lean
theorem mathoverflow_153426 :
    ∀ r : ℚ, 1 < r → r.den ≠ 1 →
      {n : ℕ | 1 ≤ n ∧ (⌊(r : ℝ) ^ n⌋₊).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/153426.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/153426.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/153426.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/153426.lean)
- [mathoverflow/153426](https://mathoverflow.net/questions/153426)
