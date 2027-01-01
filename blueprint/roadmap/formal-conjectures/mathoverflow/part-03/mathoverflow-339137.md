---
declaration: theorem
origin: cited
lean: Mathoverflow339137.mathoverflow_339137_coefficients_in_zero_one, Mathoverflow339137.mathoverflow_339137, Mathoverflow339137.mathoverflow_339137_probabilistic
statement: formalized
---

# Mathoverflow 339137

> Why do polynomials with coefficients 0,1
>  like to have only factors with 0,1
>  coefficients?
>
> *Reference:* [mathoverflow/339137](https://mathoverflow.net/questions/339137)
> asked by user [*Sil*](https://mathoverflow.net/users/136794/sil)

*Quoted from [FormalConjectures/Mathoverflow/339137.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/339137.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open, 1 solved and 1 textbook result. It also has 4 API statements, counted here but not shown.

## `Mathoverflow339137.mathoverflow_339137_coefficients_in_zero_one`

Proved here.

> Both monic nonnegative factors of a 0-1 product have coefficients in `[0, 1]`.

```lean
theorem mathoverflow_339137_coefficients_in_zero_one (P Q R : ℝ[X])
    (hP : P.Monic) (hQ : Q.Monic)
    (hPn : ∀ c ∈ P.coeffs, 0 ≤ c) (hQn : ∀ c ∈ Q.coeffs, 0 ≤ c)
    (hR : R = P * Q) (hR01 : IsZeroOne R) :
    (∀ n, P.coeff n ∈ Set.Icc (0 : ℝ) 1) ∧ (∀ n, Q.coeff n ∈ Set.Icc (0 : ℝ) 1)
```

Category `research solved`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/339137.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/339137.lean#L107).

## `Mathoverflow339137.mathoverflow_339137`

Open: stated without proof.

> Let $P(x), Q(x) ∈ ℝ[x]$ be two monic polynomials with non-negative coefficients.
> If $R(x) = P(x)Q(x)$ is a $0,1$ polynomial (coefficients only from $\{0,1\}$), then $P(x)$ and $Q(x)$
> are also $0, 1$ polynomials.

```lean
theorem mathoverflow_339137 (P Q R : ℝ[X]) (hP: P.Monic) (hQ : Q.Monic)
    (hp : ∀ c ∈ P.coeffs, 0 ≤ c) (hq : ∀ c ∈ Q.coeffs, 0 ≤ c)
    (h : R = P * Q) (hR : IsZeroOne R) :
    IsZeroOne P ∧ IsZeroOne Q
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/339137.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/339137.lean#L121).

## `Mathoverflow339137.mathoverflow_339137_probabilistic`

Textbook result, stated without proof. A Lean proof is at [https://github.com/lefttosolve2/open-math-agents/blob/c74058345499a062db36b5cae304204e71fa674f/proofs/Mathoverflow339137.mathoverflow_339137_probabilistic.lean#L317](https://github.com/lefttosolve2/open-math-agents/blob/c74058345499a062db36b5cae304204e71fa674f/proofs/Mathoverflow339137.mathoverflow_339137_probabilistic.lean#L317).

> Green's Open Problem 28 is the probabilistic reformulation of Mathoverflow 339137.
>
> Suppose that $X, Y$ are two finitely-supported independent random variables taking integer values,
> and such that $X + Y$ is uniformly distributed on its range. Are $X$ and $Y$ themselves uniformly
> distributed on their ranges?
>
> Mathematically, this equivalence is established via Probability Generating Functions (PGFs),
> shifting the support to $\mathbb{N}$, and appropriately scaling the coefficients.

```lean
theorem mathoverflow_339137_probabilistic :
    type_of% Mathoverflow339137.mathoverflow_339137 ↔ type_of% Green28.green_28
```

Category `textbook`; AMS [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Mathoverflow/339137.lean, line 139](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/339137.lean#L139).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/339137.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/339137.lean)
- [mathoverflow/339137](https://mathoverflow.net/questions/339137)
