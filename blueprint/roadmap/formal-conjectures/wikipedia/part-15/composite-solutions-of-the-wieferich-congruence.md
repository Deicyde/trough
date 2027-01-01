---
declaration: theorem
origin: cited
lean: WieferichPseudoprime.exists_composite_wieferich_pseudoprime
statement: formalized
---

# Composite solutions of the Wieferich congruence

> A Wieferich prime is a prime $p$ such that $p^2 \mid 2^{p-1} - 1$. The same congruence can be
> asked of composite numbers. A composite $c > 1$ with $c^2 \mid 2^{c-1} - 1$ is called a
> base-$2$ Wieferich pseudoprime. Wikipedia's list of unsolved problems in mathematics asks whether
> any such composite exists, and OEIS A001220 records the conjecture of Thomas Ordowski (2016) that
> every integer $n > 1$ with $n^2 \mid 2^{n-1} - 1$ is a Wieferich prime. No base-$2$ Wieferich
> pseudoprime is known.
>
> Any composite solution must be odd, must be a base-$2$ Fermat pseudoprime, and must have only
> Wieferich primes as prime factors.
>
> *References:*
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Prime_numbers)
> - [OEIS A001220](https://oeis.org/A001220), comment of Thomas Ordowski, Dec 21 2016

*Quoted from [FormalConjectures/Wikipedia/WieferichPseudoprime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/WieferichPseudoprime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `WieferichPseudoprime.exists_composite_wieferich_pseudoprime`

Open: stated without proof.

> Is there a composite number $c$ such that $c^2 \mid 2^{c-1} - 1$?

```lean
theorem exists_composite_wieferich_pseudoprime :
    ∃ c : ℕ, 1 < c ∧ ¬ c.Prime ∧ c ^ 2 ∣ 2 ^ (c - 1) - 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/WieferichPseudoprime.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/WieferichPseudoprime.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/WieferichPseudoprime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/WieferichPseudoprime.lean)
- [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Prime_numbers)
