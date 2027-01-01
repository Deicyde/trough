---
declaration: theorem
origin: cited
lean: Mathoverflow518465.mathoverflow_518465
statement: formalized
---

# Mathoverflow 518465

> Consider the equation
>
> $$n^{n+1}+(n+1)^{n+2}=y^k$$
>
> in positive integers $n,y$ and integers $k\ge 2$.
> It is conjectured that $(n,y,k)=(1,3,2)$ is the only solution.
>
> *References:*
> - [mathoverflow/518465](https://mathoverflow.net/questions/518465), asked by user
>   [*John1113312*](https://mathoverflow.net/users/602121/john1113312).

*Quoted from [FormalConjectures/Mathoverflow/518465.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518465.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow518465.mathoverflow_518465`

Open: stated without proof.

> The only solution of $n^{n+1}+(n+1)^{n+2}=y^k$ in positive integers $n,y$ and integers
> $k\ge 2$ is $(n,y,k)=(1,3,2)$.

```lean
theorem mathoverflow_518465 (n y k : ℕ) (hn : 0 < n) (hy : 0 < y) (hk : 2 ≤ k)
    (h : n ^ (n + 1) + (n + 1) ^ (n + 2) = y ^ k) :
    n = 1 ∧ y = 3 ∧ k = 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/518465.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518465.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518465.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518465.lean)
- [mathoverflow/518465](https://mathoverflow.net/questions/518465)
