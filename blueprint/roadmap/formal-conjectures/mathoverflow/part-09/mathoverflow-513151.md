---
declaration: theorem
origin: cited
lean: Mathoverflow513151.mathoverflow_513151
statement: formalized
---

# Mathoverflow 513151

> Let $a_1=1$ and $a_{n+1}=a_n+\varphi(a_n)$, where $\varphi$ is Euler's totient function.
> Are there infinitely many indices $n$ for which $a_n$ is squarefree? The sequence begins
> $1,2,3,5,9,15,23,45,69,113,\dots$.
>
> *References:*
> - [mathoverflow/513151](https://mathoverflow.net/questions/513151), asked by user
>   [*Budou*](https://mathoverflow.net/users/595046/budou).
> - [A074693](https://oeis.org/A074693)

*Quoted from [FormalConjectures/Mathoverflow/513151.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513151.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow513151.mathoverflow_513151`

Open: stated without proof.

> Are there infinitely many indices $n\ge 1$ for which $a_n$ is squarefree?

```lean
theorem mathoverflow_513151 :
    {n : ℕ | 0 < n ∧ Squarefree (a n)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/513151.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513151.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/513151.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513151.lean)
- [mathoverflow/513151](https://mathoverflow.net/questions/513151)
