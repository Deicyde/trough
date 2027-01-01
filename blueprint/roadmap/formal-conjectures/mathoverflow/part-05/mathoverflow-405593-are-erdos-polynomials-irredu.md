---
declaration: theorem
origin: cited
lean: Mathoverflow405593.mathoverflow_405593
statement: formalized
---

# Mathoverflow 405593: Are Erdős polynomials irreducible?

> Define the Erdős polynomial by
> $f_n(x) := \sum_{0 \leq i,j \leq n} x^{ij}$.
>
> Is $f_n(x)$ irreducible over $\mathbb{Q}$ for every $n \geq 1$?
>
> The constant polynomial $f_0(x) = 1$ is a unit, so the question is stated for $n \geq 1$.
> The polynomial is irreducible for all $n \leq 20$, and computational checks reported in the
> comments extend this to $n \leq 232$.
>
> *References:*
> - [mathoverflow/405593](https://mathoverflow.net/questions/405593).
> - [OEIS A027424](https://oeis.org/A027424).

*Quoted from [FormalConjectures/Mathoverflow/405593.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/405593.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow405593.mathoverflow_405593`

Open: stated without proof.

> Is the Erdős polynomial $f_n$ irreducible over $\mathbb{Q}$ for every $n \geq 1$?

```lean
theorem mathoverflow_405593 :
    ∀ n : ℕ, 1 ≤ n → Irreducible (erdosPolynomial n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/405593.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/405593.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/405593.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/405593.lean)
- [mathoverflow/405593](https://mathoverflow.net/questions/405593)
