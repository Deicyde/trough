---
declaration: theorem
origin: cited
lean: OeisA134876.proth_prime_count_asymptotic
statement: formalized
---

# Number of Proth primes with a fixed exponent

> For a positive integer $n$, count the odd integers $k < 2^n$ for which $k2^n+1$ is prime.
> These counts form OEIS A134876.
>
> *References:*
> - [A134876](https://oeis.org/A134876)

*Quoted from [FormalConjectures/OEIS/134876.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/134876.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements, counted here but not shown.

## `OeisA134876.proth_prime_count_asymptotic`

Open: stated without proof.

> "Conjecture: $a(n) \sim C \cdot 2^n / n$, where $C = 1/(2 \log 2) = 0.7213475\ldots$"

```lean
theorem proth_prime_count_asymptotic :
    Filter.Tendsto (fun n : ℕ =>
      (a n : ℝ) / ((2 : ℝ) ^ n / (2 * Real.log 2 * (n : ℝ))))
      Filter.atTop (nhds 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/134876.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/134876.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/134876.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/134876.lean)
- [A134876](https://oeis.org/A134876)
