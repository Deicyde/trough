---
declaration: theorem
origin: cited
lean: Mathoverflow518055.prime_sidon_exponent
statement: formalized
---

# Growth exponents of infinite Sidon sets of primes

> *References:*
> - [tianyi_ye, MathOverflow 518055](https://mathoverflow.net/questions/518055)

*Quoted from [FormalConjectures/Mathoverflow/518055.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518055.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518055.prime_sidon_exponent`

Open: stated without proof.

> For each $c<1/2$, can an infinite Sidon set of primes be chosen with lower
> counting exponent at least $c$? Integer cutoffs suffice since the count is
> constant between successive integers and $\log(n+1)/\log n$ tends to one.

```lean
theorem prime_sidon_exponent :
    ∀ c : ℝ, c < 1 / 2 → ∃ A : Set ℕ, A.Infinite ∧ A ⊆ {p | Nat.Prime p} ∧ IsSidon A ∧
      c ≤ liminf (fun n : ℕ ↦ Real.log ((A ∩ Set.Icc 1 n).ncard : ℝ) /
        Real.log (n : ℝ)) atTop
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/518055.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518055.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518055.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518055.lean)
- [tianyi_ye, MathOverflow 518055](https://mathoverflow.net/questions/518055)
