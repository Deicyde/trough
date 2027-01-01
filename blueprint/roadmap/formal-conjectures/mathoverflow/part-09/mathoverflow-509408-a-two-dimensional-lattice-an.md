---
declaration: theorem
origin: cited
lean: Mathoverflow509408.mathoverflow_509408, Mathoverflow509408.mathoverflow_509408.variants.primes
statement: formalized
---

# Mathoverflow 509408: A two-dimensional lattice analogue of Cramér's conjecture

> The following conjecture generalizes a strong form of Cramér's conjecture on prime gaps.
> For coprime integers $1\lt x\lt y$, it asks for a prime $nx+my$ with positive coefficients
> $n$ and $m$ bounded by $\lceil\ln^2 y\rceil$ and $\lceil\ln^2 x\rceil$, respectively.
> Taking $x=2$ forces $m=1$, which gives a Cramér-type condition on primes shortly after $y$.
>
> *References:*
> - [mathoverflow/509408](https://mathoverflow.net/questions/509408).
> - Asked by [*Đào Thanh Oai*](https://mathoverflow.net/users/122662/%c4%90%c3%a0o-thanh-oai).

*Quoted from [FormalConjectures/Mathoverflow/509408.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509408.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow509408.mathoverflow_509408`

Open: stated without proof.

> For all coprime integers $1\lt x\lt y$, there exist positive integers
> $n\le\lceil\ln^2 y\rceil$ and $m\le\lceil\ln^2 x\rceil$ such that $nx+my$ is prime.

```lean
theorem mathoverflow_509408 :
    ∀ x y : ℕ, 1 < x → x < y → Nat.Coprime x y →
      ∃ n m : ℕ, 1 ≤ n ∧ 1 ≤ m ∧
        (n : ℤ) ≤ ⌈Real.log (y : ℝ) ^ 2⌉ ∧
        (m : ℤ) ≤ ⌈Real.log (x : ℝ) ^ 2⌉ ∧
        (n * x + m * y).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/509408.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509408.lean#L40).

## `Mathoverflow509408.mathoverflow_509408.variants.primes`

Open: stated without proof.

> The restricted conjecture: the same conclusion when $x\lt y$ are both primes.

```lean
theorem mathoverflow_509408.variants.primes :
    ∀ x y : ℕ, x.Prime → y.Prime → x < y →
      ∃ n m : ℕ, 1 ≤ n ∧ 1 ≤ m ∧
        (n : ℤ) ≤ ⌈Real.log (y : ℝ) ^ 2⌉ ∧
        (m : ℤ) ≤ ⌈Real.log (x : ℝ) ^ 2⌉ ∧
        (n * x + m * y).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/509408.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509408.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/509408.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509408.lean)
- [mathoverflow/509408](https://mathoverflow.net/questions/509408)
