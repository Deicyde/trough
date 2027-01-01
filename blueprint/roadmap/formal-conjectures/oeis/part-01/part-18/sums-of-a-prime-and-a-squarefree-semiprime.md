---
declaration: theorem
origin: cited
lean: OeisA282192.prime_squarefree_semiprime_sums
statement: formalized
---

# Sums of a prime and a squarefree semiprime

> The sequence counts representations of $n$ as a prime plus a product of two distinct primes.
> The prime summand may also be one of the factors, as in $8=2+2\cdot3$.
>
> *References:*
> - [A282192](https://oeis.org/A282192)
> - [A006881](https://oeis.org/A006881)

*Quoted from [FormalConjectures/OEIS/282192.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/282192.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements and 1 API statement, counted here but not shown.

## `OeisA282192.prime_squarefree_semiprime_sums`

Open: stated without proof.

> "Conjecture: a(n) > 0 for all n > 30."

```lean
theorem prime_squarefree_semiprime_sums : ∀ n : ℕ, 30 < n → 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/282192.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/282192.lean#L89).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/282192.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/282192.lean)
- [A282192](https://oeis.org/A282192)
