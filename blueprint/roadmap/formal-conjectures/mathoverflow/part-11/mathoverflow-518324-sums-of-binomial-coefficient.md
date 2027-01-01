---
declaration: theorem
origin: cited
lean: Mathoverflow518324.mathoverflow_518324
statement: formalized
---

# Mathoverflow 518324: Sums of binomial coefficients of equal powers

> The question asks whether there exist an integer $n\ge3$ and positive integers $A,B,C,X,Y,Z$
> with $A\lt X$, $B\lt Y$ and $C\lt Z$ such that
> $\binom{X^n}{A^n}+\binom{Y^n}{B^n}=\binom{Z^n}{C^n}$.
> As in the source, only binomial coefficients $\binom{i}{j}$ with $1\le j\lt i$ are considered.
>
> *References:*
> - [mathoverflow/518324](https://mathoverflow.net/questions/518324).
> - Asked by [*tianyi_ye*](https://mathoverflow.net/users/600188/tianyi-ye).

*Quoted from [FormalConjectures/Mathoverflow/518324.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518324.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518324.mathoverflow_518324`

Open: stated without proof.

> Is there an integer $n\ge3$ and positive integers $A\lt X$, $B\lt Y$, $C\lt Z$ such that
> $\binom{X^n}{A^n}+\binom{Y^n}{B^n}=\binom{Z^n}{C^n}$?

```lean
theorem mathoverflow_518324 :
    ∃ n A B C X Y Z : ℕ, 3 ≤ n ∧
      0 < A ∧ A < X ∧ 0 < B ∧ B < Y ∧ 0 < C ∧ C < Z ∧
      (X ^ n).choose (A ^ n) + (Y ^ n).choose (B ^ n) = (Z ^ n).choose (C ^ n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/518324.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518324.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518324.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518324.lean)
- [mathoverflow/518324](https://mathoverflow.net/questions/518324)
