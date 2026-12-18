---
declaration: theorem
origin: cited
lean: OeisA175386.a_ne_one
statement: formalized
---

# Denominators of $\sum_{k=1}^n \frac{1}{k 2^k}$

> $a(n)$ is the denominator of the sum
>
> $$\sum_{i=1}^n \frac{1}{i} \binom{2n-i-1}{i-1}$$
>
> *References:*
> - [A175386](https://oeis.org/A175386)
> - [arxiv/2605.22763](https://arxiv.org/abs/2605.22763) *Advancing Mathematics Research with AI-Driven Formal Proof Search* by George Tsoukalas et al.

*Quoted from [FormalConjectures/OEIS/175386.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/175386.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA175386.a_ne_one`

Solved: stated here; a Lean proof is at [https://github.com/mo271/formal-conjectures/blob/a32396489dcb8f86c3549b93aa358ac6a10a3a1f/FormalConjectures/OEIS/175386.wip.lean#L304](https://github.com/mo271/formal-conjectures/blob/a32396489dcb8f86c3549b93aa358ac6a10a3a1f/FormalConjectures/OEIS/175386.wip.lean#L304).

> We conjecture that $\sum_{i=1}^{n} \frac{1}{i} \binom{2n-i-1}{i-1}$ is not an integer for $n > 1$.
>
> A formal proof has been found with the methods described in
> [arxiv/2605.22763](https://arxiv.org/abs/2605.22763).

```lean
theorem a_ne_one (n : ℕ) (hn : 1 < n) : a n ≠ 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/175386.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/175386.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/175386.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/175386.lean)
- [A175386](https://oeis.org/A175386)
