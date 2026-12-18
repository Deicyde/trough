---
declaration: theorem
origin: cited
lean: OeisA383244.infinitely_many_gap_product_primes
statement: formalized
---

# Primes from consecutive-prime gap products

> For consecutive primes $q\lt r$, consider $qr(r-q)+1$. OEIS A383244 lists the prime values,
> ordered by the index of $q$. The predicate $A$ records membership in this list. The list begins
> $7,31,71,647,4003,6883,3527,\ldots$ and is not increasing in value.
>
> *References:*
> - [OEIS A383244](https://oeis.org/A383244)
> - [OEIS A383242](https://oeis.org/A383242)

*Quoted from [FormalConjectures/OEIS/383244.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/383244.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 2 API statements, counted here but not shown.

## `OeisA383244.infinitely_many_gap_product_primes`

Open: stated without proof.

> "Conjecture: there are infinitely many such primes."

```lean
theorem infinitely_many_gap_product_primes : {p : ℕ | A p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/383244.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/383244.lean#L97).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/383244.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/383244.lean)
- [OEIS A383244](https://oeis.org/A383244)
