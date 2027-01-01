---
declaration: theorem
origin: cited
lean: Erdos380.erdos_380
statement: formalized
---

# Erdős Problem 380

> *References:*
> - [erdosproblems.com/380](https://www.erdosproblems.com/380)
> - [Ta26c] T. Tao, *Products of consecutive integers with unusual anatomy*.
>   [arXiv:2603.27990v3](https://arxiv.org/abs/2603.27990v3) (2026),
>   Definitions 1.2 and 1.4, Theorem 1.7.

*Quoted from [FormalConjectures/ErdosProblems/380.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/380.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/380](https://www.erdosproblems.com/380).

The file states 1 research or textbook statement: 1 solved. It also has 41 API statements, counted here but not shown.

## `Erdos380.erdos_380`

Solved: stated here without proof.

> We call an interval $[u,v]$ 'bad' if the greatest prime factor of $\prod_{u\leq m\leq v}m$
> occurs with an exponent greater than $1$. Let $B(x)$ count the number of $n\leq x$ which
> are contained in at least one bad interval. Is it true that
>
> $$B(x)\sim \#\{ n\leq x: P(n)^2\mid n\},$$
>
> where $P(n)$ is the largest prime factor of $n$?
>
> Tao [Ta26c] has proved this asymptotic. See also
> [the external Lean development](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos380.lean#L67-L69).
>
> Intervals are positive and nonempty. The integer $1$ is not bad because it has no prime factors.
> The witness interval for a counted integer may extend beyond $x$.

```lean
theorem erdos_380 : MainTarget
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/380.lean, line 504](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/380.lean#L504).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/380.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/380.lean)
- [erdosproblems.com/380](https://www.erdosproblems.com/380)
