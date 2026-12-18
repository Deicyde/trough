---
declaration: theorem
origin: cited
lean: OeisA95017.lesser_twin_in_each_interval
statement: formalized
---

# Lesser twin primes between consecutive powers of two

> For $n \ge 1$, count the primes $p$ in $(2^n,2^{n+1}]$ for which $p+2$ is prime.
> The larger prime can lie outside the interval, as in the pair $(3,5)$ for $n=1$.
>
> *References:*
> - [A095017](https://oeis.org/A095017)
> - [A001359](https://oeis.org/A001359)

*Quoted from [FormalConjectures/OEIS/95017.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/95017.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 1 API statement, counted here but not shown.

## `OeisA95017.lesser_twin_in_each_interval`

Open: stated without proof.

> "Conjecture: a(n) > 0 for all n."
>
> The sequence starts at $n=1$.

```lean
theorem lesser_twin_in_each_interval : ∀ n : ℕ, 1 ≤ n → 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/95017.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/95017.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/95017.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/95017.lean)
- [A095017](https://oeis.org/A095017)
