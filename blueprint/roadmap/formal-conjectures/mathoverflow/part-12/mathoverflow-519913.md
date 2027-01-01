---
declaration: theorem
origin: cited
lean: Mathoverflow519913.mathoverflow_519913
statement: formalized
---

# Mathoverflow 519913

> A Pythagorean area is the area of a right triangle with positive integer sides.
> A congruent number is the area of a right triangle with rational sides.
> The conjecture states that every Pythagorean area $N\notin\{6,24,96\}$ is a sum of two
> congruent primes.
>
> *References:*
> - [mathoverflow/519913](https://mathoverflow.net/questions/519913), asked by user
>   [*DURGA SHANKAR AAKODIA*](https://mathoverflow.net/users/583400/durga-shankar-aakodia).

*Quoted from [FormalConjectures/Mathoverflow/519913.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519913.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow519913.mathoverflow_519913`

Open: stated without proof.

> Every Pythagorean area other than $6$, $24$, and $96$ is the sum of two congruent primes.

```lean
theorem mathoverflow_519913 (N : ℕ) (hN : IsPythagoreanArea N)
    (h6 : N ≠ 6) (h24 : N ≠ 24) (h96 : N ≠ 96) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ CongruentNumber.congruentNumber p ∧
      CongruentNumber.congruentNumber q ∧ N = p + q
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519913.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519913.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519913.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519913.lean)
- [mathoverflow/519913](https://mathoverflow.net/questions/519913)
