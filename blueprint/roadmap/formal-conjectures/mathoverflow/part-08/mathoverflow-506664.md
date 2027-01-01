---
declaration: theorem
origin: cited
lean: Mathoverflow506664.mathoverflow_506664
statement: formalized
---

# Mathoverflow 506664

> Let $a\in[18/27,19/27]$ and $c\in[20/27,21/27]$ be rational numbers with finite ternary
> expansions
>
> $$a=\sum_{i=1}^k\frac{a_i}{3^i},\qquad c=\sum_{i=1}^k\frac{c_i}{3^i},$$
>
> where each $a_i,c_i\in\{0,2\}$, with $a_1=c_1=2$, $a_2=c_2=0$, $a_3=0$, and $c_3=2$.
> Let $L=3^{-k}$ for an integer $k\ge 5$.
> Are there infinitely many triples $(a,c,L)$ such that
>
> $$a^2+\left(c+\frac{2L}{3}\right)^2<1\lt \left(a+\frac{L}{3}\right)^2+(c+L)^2$$
>
> and
>
> $$\left(a+\frac{2L}{3}\right)^2+c^2<1\lt \left(c+\frac{L}{3}\right)^2+(a+L)^2?$$
>
> An affirmative answer would imply that the unit circle contains uncountably many points whose
> coordinates are transcendental numbers in the middle-third Cantor set.
>
> *References:*
> - [mathoverflow/506664](https://mathoverflow.net/questions/506664), asked by user
>   [*user109015*](https://mathoverflow.net/users/109015/user109015).

*Quoted from [FormalConjectures/Mathoverflow/506664.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/506664.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow506664.mathoverflow_506664`

Open: stated without proof.

> Are there infinitely many triples $(a,c,L)$ satisfying the stated conditions?

```lean
theorem mathoverflow_506664 : solutions.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/506664.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/506664.lean#L64).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/506664.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/506664.lean)
- [mathoverflow/506664](https://mathoverflow.net/questions/506664)
