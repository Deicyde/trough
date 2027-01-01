---
declaration: theorem
origin: cited
lean: Mathoverflow516457.mathoverflow_516457
statement: formalized
---

# Mathoverflow 516457

> Write $T(p, b)$ for the power tower of height $b \ge 1$ with base $p$. For an integer
> $r > 1$, let $d_b(p, r)$ be the largest nonnegative integer $j$ such that
> $T(p, b+1) \equiv T(p, b) \pmod{r^j}$. A prime $p$ is *restless* for $r$ if the differences
> $d_{b+1}(p, r) - d_b(p, r)$ are not eventually constant. For each nonsquarefree $r$, let $m(r)$
> be the smallest restless prime. Is $m(r) \ne 5$ for every nonsquarefree integer $r > 1$?
>
> *References:*
> - [mathoverflow/516457](https://mathoverflow.net/questions/516457), asked by user
>   [*Marco Ripà*](https://mathoverflow.net/users/481829/marco-rip%c3%a0).

*Quoted from [FormalConjectures/Mathoverflow/516457.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516457.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow516457.mathoverflow_516457`

Open: stated without proof.

> Is it true that, for every nonsquarefree integer $r > 1$, the prime $5$ is not the smallest
> restless prime for $r$? The prime $5$ is the smallest restless prime exactly when $5$ is restless
> and neither $2$ nor $3$ is restless.

```lean
theorem mathoverflow_516457 :
    ∀ r : ℕ, 1 < r → ¬ Squarefree r →
      ¬ (IsRestless 5 r ∧ ¬ IsRestless 2 r ∧ ¬ IsRestless 3 r)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516457.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516457.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516457.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516457.lean)
- [mathoverflow/516457](https://mathoverflow.net/questions/516457)
