---
declaration: theorem
origin: cited
lean: Mathoverflow480766.mathoverflow_480766
statement: formalized
---

# Mathoverflow 480766

> Are there infinitely many triples of integers $(x,y,z)$ satisfying
> $x^4+y^3+z^2+1=0$? Since $\frac14+\frac13+\frac12>1$, heuristics suggest that there are
> infinitely many solutions.
>
> *References:*
> - [mathoverflow/480766](https://mathoverflow.net/questions/480766), asked by user
>   [*Bogdan Grechuk*](https://mathoverflow.net/users/89064/bogdan-grechuk).
> - B. Grechuk, *A systematic approach to Diophantine equations: open problems*,
>   [arXiv:2404.08518](https://arxiv.org/abs/2404.08518).

*Quoted from [FormalConjectures/Mathoverflow/480766.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480766.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow480766.mathoverflow_480766`

Open: stated without proof.

> Are there infinitely many integer solutions $(x,y,z)$ of $x^4+y^3+z^2+1=0$?

```lean
theorem mathoverflow_480766 :
    {t : ℤ × ℤ × ℤ | t.1 ^ 4 + t.2.1 ^ 3 + t.2.2 ^ 2 + 1 = 0}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/480766.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480766.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/480766.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480766.lean)
- [mathoverflow/480766](https://mathoverflow.net/questions/480766)
