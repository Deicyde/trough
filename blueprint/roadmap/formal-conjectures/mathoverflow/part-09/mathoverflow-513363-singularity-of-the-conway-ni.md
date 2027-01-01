---
declaration: theorem
origin: cited
lean: Mathoverflow513363.mathoverflow_513363
statement: formalized
---

# Mathoverflow 513363: Singularity of the Conway nim-multiplication table

> Conway's nim-multiplication is defined recursively by
>
> $$a\otimes b=\operatorname{mex}\{(a'\otimes b)\oplus(a\otimes b')\oplus(a'\otimes b'):
> 0\le a'\lt a,\ 0\le b'\lt b\},$$
>
> where $\oplus$ is bitwise exclusive or and $\operatorname{mex}$ is the least missing nonnegative
> integer. Let $M_n$ be the integer matrix with entries $i\otimes j$ for $1\le i,j\le n$,
> interpreted as ordinary integers.
>
> *References:*
> - [mathoverflow/513363](https://mathoverflow.net/questions/513363).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/513363.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513363.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow513363.mathoverflow_513363`

Open: stated without proof.

> The matrix $M_n$ is nonsingular for all $1162\le n\le 65538$, and the next singular
> interval is exactly $[65539,131068]$.

```lean
theorem mathoverflow_513363 :
    (∀ n : ℕ, 1162 ≤ n → n ≤ 65538 → (M n).det ≠ 0) ∧
    (∀ n : ℕ, 65539 ≤ n → n ≤ 131068 → (M n).det = 0) ∧
    (M 131069).det ≠ 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Mathoverflow/513363.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513363.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/513363.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513363.lean)
- [mathoverflow/513363](https://mathoverflow.net/questions/513363)
