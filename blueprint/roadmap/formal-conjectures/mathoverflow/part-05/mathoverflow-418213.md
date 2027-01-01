---
declaration: theorem
origin: cited
lean: Mathoverflow418213.mathoverflow_418213
statement: formalized
---

# Mathoverflow 418213

> For an integer $n \ge 2$, define $a(0, n) = n$ and
>
> $$a(m, n) = a(m - 1, n) + \gcd\bigl(a(m - 1, n), n - m\bigr) \qquad (1 \le m < n).$$
>
> The author conjectures that $a(n - 1, n)$ is prime for every $n \ge 2$.
> The first values, for $n = 2, 3, 4, \dots$, are $3, 5, 7, 11, 11, 13, 17, \dots$.
>
> *References:*
> - [mathoverflow/418213](https://mathoverflow.net/questions/418213).
> - [A375345](https://oeis.org/A375345)

*Quoted from [FormalConjectures/Mathoverflow/418213.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418213.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow418213.mathoverflow_418213`

Open: stated without proof.

> For every integer $n \ge 2$, the value $a(n - 1, n)$ is prime.

```lean
theorem mathoverflow_418213 : ∀ n : ℕ, 2 ≤ n → (a (n - 1) n).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/418213.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418213.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/418213.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418213.lean)
- [mathoverflow/418213](https://mathoverflow.net/questions/418213)
