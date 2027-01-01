---
declaration: theorem
origin: cited
lean: Mathoverflow378147.mathoverflow_378147
statement: formalized
---

# Mathoverflow 378147: Growth of a restricted divisor sum

> For natural numbers $m$ and $k$, let $D_m(k)$ be the number of divisors $d > 1$ of $k$ with
> $d \equiv 1 \pmod m$. This file asks whether
>
> $$a_n = 1 + \sum_{0 \le j < n} D_{2j+1}(n-j)$$
>
> tends to infinity as $n \to \infty$.
>
> *References:*
> - [mathoverflow/378147](https://mathoverflow.net/questions/378147).
> - Asked by [*Nick Belane*](https://mathoverflow.net/users/165036/nick-belane).

*Quoted from [FormalConjectures/Mathoverflow/378147.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/378147.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow378147.mathoverflow_378147`

Open: stated without proof.

> Does $a_n$ tend to infinity as $n \to \infty$?

```lean
theorem mathoverflow_378147 :
    Tendsto a atTop atTop
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/378147.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/378147.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/378147.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/378147.lean)
- [mathoverflow/378147](https://mathoverflow.net/questions/378147)
