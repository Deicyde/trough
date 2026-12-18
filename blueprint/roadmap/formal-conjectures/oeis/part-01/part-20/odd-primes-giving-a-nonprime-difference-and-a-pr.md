---
declaration: theorem
origin: cited
lean: OeisA400895.gupta_conjecture
statement: formalized
---

# Odd primes giving a nonprime difference and a prime difference

> For each $n \ge 2$, the sequence counts the odd primes $p < 2n$ for which $2n-p$ is
> nonprime and $4n-p$ is prime. In particular, $2n-p$ may equal $1$.
>
> *References:*
> - [A400895](https://oeis.org/A400895)

*Quoted from [FormalConjectures/OEIS/400895.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/400895.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements and 1 API statement, counted here but not shown.

## `OeisA400895.gupta_conjecture`

Open: stated without proof.

> "Conjecture: a(n) > 0 for all n > 12 (i.e., for every even integer m > 24, there exists at least
> one odd prime p < m such that m - p is not prime and 2m - p is prime)."

```lean
theorem gupta_conjecture (n : ℕ) (hn : 12 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/400895.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/400895.lean#L92).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/400895.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/400895.lean)
- [A400895](https://oeis.org/A400895)
