---
declaration: theorem
origin: cited
lean: Erdos779.erdos_779, Erdos779.erdos_779.variants.polynomial_bound
statement: formalized
---

# Erdős Problem 779

> *Reference:* [erdosproblems.com/779](https://www.erdosproblems.com/779)

*Quoted from [FormalConjectures/ErdosProblems/779.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/779.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/779](https://www.erdosproblems.com/779).

The file states 2 research or textbook statements: 2 open. It also has 2 test statements, counted here but not shown.

## `Erdos779.erdos_779`

Open: stated without proof.

> Let $n>1$ and let $P$ be the product of the first $n$ primes $p_1\lt \cdots\lt p_n$.
> Deaconescu asked whether there is always a prime $p_n\lt p\lt P$ such that $P+p$ is prime.
> See [Deaconescu, p. 120](https://doi.org/10.2307/2975810).

```lean
theorem erdos_779 : ∀ n : ℕ, 1 < n → ∃ p, IsWitness n p
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/779.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/779.lean#L43).

## `Erdos779.erdos_779.variants.polynomial_bound`

Open: stated without proof.

> Erdős expected that the least such prime satisfies $p\leq n^{O(1)}$.
> Since $n\geq 2$, a multiplicative constant can be absorbed into the exponent.

```lean
theorem erdos_779.variants.polynomial_bound :
    ∃ C : ℕ, ∀ n : ℕ, 1 < n → ∃ p, IsWitness n p ∧ p ≤ n ^ C
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/779.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/779.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/779.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/779.lean)
- [erdosproblems.com/779](https://www.erdosproblems.com/779)
