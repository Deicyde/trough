---
declaration: theorem
origin: cited
lean: Mathoverflow481127.mathoverflow_481127
statement: formalized
---

# Mathoverflow 481127: Primitive integer solutions of a diagonal quintic equation

> Consider the equation $2x^5+3y^5=5z^5$. It has the solutions $(x,y,z)=(1,1,1)$ and
> $(-1,-1,-1)$. By Faltings's theorem there are only finitely many primitive integer solutions,
> but the complete set of solutions is not known.
>
> *References:*
> - [mathoverflow/481127](https://mathoverflow.net/questions/481127).
> - Asked by [*ashleigh*](https://mathoverflow.net/users/540663/ashleigh).

*Quoted from [FormalConjectures/Mathoverflow/481127.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/481127.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow481127.mathoverflow_481127`

Open: stated without proof.

> What is the complete set of primitive integer solutions of $2x^5+3y^5=5z^5$ with
> $xyz\ne0$?

```lean
theorem mathoverflow_481127 : solutions = mathoverflow_481127.answer
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/481127.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/481127.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/481127.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/481127.lean)
- [mathoverflow/481127](https://mathoverflow.net/questions/481127)
