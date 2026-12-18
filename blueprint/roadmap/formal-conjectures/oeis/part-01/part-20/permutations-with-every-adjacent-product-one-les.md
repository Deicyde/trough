---
declaration: theorem
origin: cited
lean: OeisA397619.prime_adjacent_products_add_one
statement: formalized
---

# Permutations with every adjacent product one less than a prime

> The sequence counts permutations $p$ of $1,\ldots,n$ for which $p_i p_{i+1}+1$ is prime
> whenever $1 \le i < n$. Distinct reversals count separately. The empty permutation contributes
> one at $n = 0$.
>
> *References:*
> - [A397619](https://oeis.org/A397619)

*Quoted from [FormalConjectures/OEIS/397619.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/397619.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 1 API statement, counted here but not shown.

## `OeisA397619.prime_adjacent_products_add_one`

Open: stated without proof.

> "Conjecture: a(n)>0 for all n."

```lean
theorem prime_adjacent_products_add_one (n : ℕ) : 0 < a n
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/397619.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/397619.lean#L77).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/397619.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/397619.lean)
- [A397619](https://oeis.org/A397619)
