---
declaration: theorem
origin: cited
lean: Mathoverflow432878.mathoverflow_432878
statement: formalized
---

# Mathoverflow 432878

> Does there exist a polynomial $P(x, y)$ in two variables with integer coefficients such that,
> for every positive integer $n$, $n$ is not a perfect square if and only if there are positive
> integers $x, y$ with $P(x, y) = n$? The polynomial may also take nonpositive values.
> Such a polynomial exists in three variables, for example
> $z^2 (x^2 - z y^2 - 1)^2 + z$.
>
> *References:*
> - [mathoverflow/432878](https://mathoverflow.net/questions/432878), asked by user
>   [*Prism*](https://mathoverflow.net/users/40002/prism).

*Quoted from [FormalConjectures/Mathoverflow/432878.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/432878.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow432878.mathoverflow_432878`

Open: stated without proof.

> Is there a polynomial $P \in \mathbb{Z}[x, y]$ whose positive values on pairs of positive
> integers are exactly the positive integers that are not perfect squares?

```lean
theorem mathoverflow_432878 :
    ∃ P : MvPolynomial (Fin 2) ℤ, ∀ n : ℕ, 0 < n →
      (¬ IsSquare n ↔
        ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ MvPolynomial.eval ![(x : ℤ), (y : ℤ)] P = (n : ℤ))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/432878.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/432878.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/432878.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/432878.lean)
- [mathoverflow/432878](https://mathoverflow.net/questions/432878)
