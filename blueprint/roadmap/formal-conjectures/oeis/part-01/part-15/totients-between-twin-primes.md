---
declaration: theorem
origin: cited
lean: OeisA237531.totient_between_twin_primes
statement: formalized
---

# Totients between twin primes

> For $n \ge 1$, count the integers $0 < k < n/2$ for which the totient of $k(n-k)$
> lies halfway between two primes. The equal split is excluded.
>
> *References:*
> - [A237531](https://oeis.org/A237531)
> - [A000010](https://oeis.org/A000010)

*Quoted from [FormalConjectures/OEIS/237531.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/237531.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA237531.totient_between_twin_primes`

Open: stated without proof.

> "Conjecture: a(n) > 0 for all n > 5."

```lean
theorem totient_between_twin_primes : ∀ n : ℕ, 5 < n → 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/237531.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/237531.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/237531.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/237531.lean)
- [A237531](https://oeis.org/A237531)
