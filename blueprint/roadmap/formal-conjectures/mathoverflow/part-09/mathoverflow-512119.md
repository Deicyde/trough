---
declaration: theorem
origin: cited
lean: Mathoverflow512119.mathoverflow_512119
statement: formalized
---

# Mathoverflow 512119

> For every positive integer $M$, is there a nonconstant polynomial
>
> $$f(x) = 1 + \sum_{i=1}^{M} a_i x^i, \qquad a_i \in \{0, 1, \ldots, M\},$$
>
> such that $f(1), f(2), \ldots, f(M)$ are all prime?
>
> *References:*
> - [mathoverflow/512119](https://mathoverflow.net/questions/512119), asked by user
>   [*Caelinya*](https://mathoverflow.net/users/593245/caelinya).

*Quoted from [FormalConjectures/Mathoverflow/512119.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512119.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow512119.mathoverflow_512119`

Open: stated without proof.

> For every positive integer $M$, is there a nonconstant integer polynomial $f$ of degree at
> most $M$, with constant term $1$ and all nonconstant coefficients between $0$ and $M$, such that
> $f(x)$ is prime for every integer $x$ with $1 \le x \le M$?

```lean
theorem mathoverflow_512119 :
    ∀ M : ℕ, 0 < M → ∃ f : Polynomial ℤ,
      f.natDegree ≤ M ∧ f.coeff 0 = 1 ∧
      (∀ i : ℕ, 1 ≤ i → 0 ≤ f.coeff i ∧ f.coeff i ≤ M) ∧
      (∃ i : ℕ, 1 ≤ i ∧ f.coeff i ≠ 0) ∧
      ∀ x : ℕ, 1 ≤ x → x ≤ M → Nat.Prime (f.eval (x : ℤ)).toNat
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/512119.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512119.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/512119.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512119.lean)
- [mathoverflow/512119](https://mathoverflow.net/questions/512119)
