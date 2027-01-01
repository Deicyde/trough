---
declaration: theorem
origin: cited
lean: Mathoverflow433862.mathoverflow_433862
statement: formalized
---

# Mathoverflow 433862

> Let $f_1(n)$ (respectively $f_3(n)$) be the number of natural numbers $m \le n$ whose
> greatest prime factor is congruent to $1$ (respectively $3$) modulo $4$. Does this race ever
> become equal or change leader? The two counts are equal for $n \le 2$ and for $n = 5$, and
> $f_3(n) > f_1(n)$ for $6 \le n \le 3 \times 10^{10}$ according to the source. We therefore ask
> about $n \ge 6$. Since each step changes at most one of the counts by one, a change of leader
> must pass through an equality.
>
> *References:*
> - [mathoverflow/433862](https://mathoverflow.net/questions/433862), asked by user
>   [*Nilotpal Kanti Sinha*](https://mathoverflow.net/users/23388/nilotpal-kanti-sinha).

*Quoted from [FormalConjectures/Mathoverflow/433862.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/433862.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow433862.mathoverflow_433862`

Open: stated without proof.

> Is there an $n \ge 6$ for which $f_1(n) = f_3(n)$?

```lean
theorem mathoverflow_433862 : ∃ n : ℕ, 6 ≤ n ∧ count 1 n = count 3 n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/433862.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/433862.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/433862.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/433862.lean)
- [mathoverflow/433862](https://mathoverflow.net/questions/433862)
