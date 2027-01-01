---
declaration: theorem
origin: cited
lean: Mathoverflow360182.mathoverflow_360182
statement: formalized
---

# Mathoverflow 360182: Infinitely many primes of the form $x^2+(x+y)y^2$

> Zhi-Wei Sun asked whether there are infinitely many primes of the form
> $x^2+(x+y)y^2=x^2+xy^2+y^3$ with positive integers $x$ and $y$. This would follow from his
> conjecture that every integer $n>1$ can be written as $x+y$ with positive integers $x,y$
> such that both $x+ny$ and $x^2+ny^2$ are prime.
>
> *References:*
> - [mathoverflow/360182](https://mathoverflow.net/questions/360182).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A232174](https://oeis.org/A232174).

*Quoted from [FormalConjectures/Mathoverflow/360182.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/360182.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow360182.mathoverflow_360182`

Open: stated without proof.

> Are there infinitely many primes of the form $x^2+(x+y)y^2$ with positive integers
> $x$ and $y$?

```lean
theorem mathoverflow_360182 :
    {p : ℕ | p.Prime ∧ ∃ x y : ℕ,
      0 < x ∧ 0 < y ∧ p = x ^ 2 + (x + y) * y ^ 2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/360182.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/360182.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/360182.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/360182.lean)
- [mathoverflow/360182](https://mathoverflow.net/questions/360182)
