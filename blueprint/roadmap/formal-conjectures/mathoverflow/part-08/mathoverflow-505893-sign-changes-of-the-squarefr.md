---
declaration: theorem
origin: cited
lean: Mathoverflow505893.mathoverflow_505893, Mathoverflow505893.mathoverflow_505893.variants.integer_points
statement: formalized
---

# Mathoverflow 505893: Sign changes of the squarefree counting error term

> Let $Q(x)$ be the number of squarefree positive integers at most $x$, and let
> $\Delta(x) = Q(x) - x / \zeta(2)$. It is known that $\Delta$ changes sign infinitely often. Let
> $N(x)$ be the number of sign changes of $\Delta$ on $[1, x]$. Numerical experiments and heuristics
> led the author to conjecture that $N(x) \sim x^{3/4}$ as $x \to \infty$. This file records that
> conjecture as a question.
>
> The main statement counts sign changes of $\Delta$ at real points $t_i \in [1, x]$. The variant
> `mathoverflow_505893.variants.integer_points` counts sign changes only at integer points
> $t_i \in [1, x]$.
>
> *References:*
> - [mathoverflow/505893](https://mathoverflow.net/questions/505893).

*Quoted from [FormalConjectures/Mathoverflow/505893.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/505893.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow505893.mathoverflow_505893`

Open: stated without proof.

> Is the number $N(x)$ of sign changes of $\Delta(t) = Q(t) - t / \zeta(2)$ at real points
> $t_i \in [1, x]$ asymptotic to $x^{3/4}$?

```lean
theorem mathoverflow_505893 :
    (fun x : ℝ => (signChanges x : ℝ)) ~[atTop] fun x : ℝ => x ^ (3 / 4 : ℝ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/505893.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/505893.lean#L67).

## `Mathoverflow505893.mathoverflow_505893.variants.integer_points`

Open: stated without proof.

> Is the number of sign changes of $\Delta(t) = Q(t) - t / \zeta(2)$ at integer points
> $t_i \in [1, x]$ asymptotic to $x^{3/4}$?

```lean
theorem mathoverflow_505893.variants.integer_points :
    (fun x : ℝ => (signChangesInt x : ℝ)) ~[atTop] fun x : ℝ => x ^ (3 / 4 : ℝ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/505893.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/505893.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/505893.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/505893.lean)
- [mathoverflow/505893](https://mathoverflow.net/questions/505893)
