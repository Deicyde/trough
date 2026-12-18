---
declaration: theorem
origin: cited
lean: OeisA237657.conjecture_1
statement: formalized
---

# Simultaneous primality of $\pi(m)$ and $\pi(m^2)$

> Let $\pi(x)$ count the primes at most $x$. For $n \ge 1$, the sequence counts integers
> $m$ in $(n,2n)$ for which both $\pi(m)$ and $\pi(m^2)$ are prime. The integer $m$ may
> be composite.
>
> *References:*
> - [A237657](https://oeis.org/A237657)
> - [A000720](https://oeis.org/A000720)
> - Z.-W. Sun, [Problems on combinatorial properties of primes](https://arxiv.org/abs/1402.6641),
>   Conjecture 2.15(i).

*Quoted from [FormalConjectures/OEIS/237657.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/237657.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements and 1 API statement, counted here but not shown.

## `OeisA237657.conjecture_1`

Open: stated without proof.

> "Conjecture: (i) a(n) > 0 for all n > 8."

```lean
theorem conjecture_1 (n : ℕ) (hn : 8 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/237657.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/237657.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/237657.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/237657.lean)
- [A237657](https://oeis.org/A237657)
