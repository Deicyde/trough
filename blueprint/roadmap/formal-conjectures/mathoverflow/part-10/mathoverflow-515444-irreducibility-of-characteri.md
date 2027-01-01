---
declaration: theorem
origin: cited
lean: Mathoverflow515444.mathoverflow_515444
statement: formalized
---

# Mathoverflow 515444: Irreducibility of characteristic polynomials of shifted Pascal matrices

> Define the matrix $(P_n)_{ij}=\binom{i+1}{j}$ for $0\le i,j\lt n$, obtained by starting one row
> later than in the usual Pascal matrix. The characteristic polynomials $\det(tI_n-P_n)$ were
> computed to be irreducible over $\mathbb Q$ for $1\le n\le100$.
>
> *References:*
> - [mathoverflow/515444](https://mathoverflow.net/questions/515444).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/515444.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515444.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515444.mathoverflow_515444`

Open: stated without proof.

> Is the characteristic polynomial of the shifted Pascal matrix irreducible over $\mathbb Q$
> for every $n\ge1$?

```lean
theorem mathoverflow_515444 :
    ∀ n : ℕ, 1 ≤ n → Irreducible (shiftedPascal n).charpoly
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515444.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515444.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515444.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515444.lean)
- [mathoverflow/515444](https://mathoverflow.net/questions/515444)
