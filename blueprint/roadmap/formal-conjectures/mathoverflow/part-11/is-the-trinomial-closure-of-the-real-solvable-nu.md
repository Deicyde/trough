---
declaration: theorem
origin: cited
lean: Mathoverflow518307.trinomialClosure_is_real_algebraic
statement: formalized
---

# Is the trinomial closure of the real solvable numbers real closed?

> Let $L$ be the field of real algebraic numbers whose Galois closure over $\mathbb{Q}$ has
> solvable Galois group. Let $M$ be the smallest subfield of $\mathbb{R}$ containing $L$ and
> closed under real roots of trinomials $x^n + ax + b$ with $n \ge 2$ and $a, b \in M$.
> The question asks whether $M$ is the field of all real algebraic numbers.
>
> *Reference:* [MathOverflow 518307](https://mathoverflow.net/questions/518307), asked by
> [Jayyswan](https://mathoverflow.net/users/604359/jayyswan).

*Quoted from [FormalConjectures/Mathoverflow/518307.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518307.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `Mathoverflow518307.trinomialClosure_is_real_algebraic`

Open: stated without proof.

> The trinomial closure of the real solvable numbers is the field of all real algebraic
> numbers.

```lean
theorem trinomialClosure_is_real_algebraic :
    ∀ x : ℝ, x ∈ trinomialClosure ↔ IsAlgebraic ℚ x
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/518307.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518307.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518307.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518307.lean)
- [MathOverflow 518307](https://mathoverflow.net/questions/518307)
