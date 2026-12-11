---
declaration: theorem
origin: cited
lean: GiugaSequences.problem3_odd_factors, GiugaSequences.problem3_odd_primes, GiugaSequences.problem7, GiugaSequences.problem8, GiugaSequences.problem9
statement: formalized
---

# Open problems on Giuga sequences

> *Reference:* D. Borwein, J. M. Borwein, P. B. Borwein and R. Girgensohn,
> *Giuga's conjecture on primality*, Amer. Math. Monthly **103** (1996), 40–50, §4 "Open problems".
>
> A *Giuga sequence* is a finite increasing sequence of integers `n₁ < ⋯ < nₘ` with
> `∑ 1/nᵢ - ∏ 1/nᵢ` a natural number. A counterexample to Giuga's conjecture (see
> `FormalConjectures/Wikipedia/AgohGiuga.lean`) would have its prime factors forming a Giuga sequence
> consisting of primes (a *proper* Giuga sequence).

*Quoted from [FormalConjectures/Paper/GiugaSequences.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 2 open and 3 solved. It also has 1 test statement, counted here but not shown.

## `GiugaSequences.problem3_odd_factors`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000035](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000035).

> Problem 3 (odd factors): find a Giuga sequence which consists of odd factors only, or prove that
> none exist.
>
> Solved: there is an odd Giuga sequence of 26 terms and value 1.

```lean
theorem problem3_odd_factors :
    ∃ S : Finset ℕ, ∃ v, IsGiugaSequence S v ∧ ∀ x ∈ S, Odd x
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/GiugaSequences.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean#L60).

## `GiugaSequences.problem3_odd_primes`

Open: stated without proof.

> Problem 3 (odd primes): find a Giuga sequence which consists of odd primes only, or prove that none
> exist. If there were none, Giuga's conjecture would be proved.

```lean
theorem problem3_odd_primes :
    ∃ S : Finset ℕ, ∃ v, IsGiugaSequence S v ∧ ∀ x ∈ S, Odd x ∧ x.Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/GiugaSequences.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean#L69).

## `GiugaSequences.problem7`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000035](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000035).

> Problem 7: are there Giuga sequences with a sum-minus-product value higher than 1?

```lean
theorem problem7 : ∃ S : Finset ℕ, ∃ v, IsGiugaSequence S v ∧ 1 < v
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/GiugaSequences.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean#L78).

## `GiugaSequences.problem8`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000035](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000035).

> Problem 8: are there two distinct Giuga sequences whose elements have the same product?

```lean
theorem problem8 :
    ∃ S T : Finset ℕ, ∃ v w, S ≠ T ∧ IsGiugaSequence S v ∧ IsGiugaSequence T w ∧
      ∏ x ∈ S, x = ∏ x ∈ T, x
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/GiugaSequences.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean#L86).

## `GiugaSequences.problem9`

Open: stated without proof.

> Problem 9: can each integer be a factor in a Giuga sequence?

```lean
theorem problem9 :
    ∀ n, 2 ≤ n → ∃ S : Finset ℕ, ∃ v, IsGiugaSequence S v ∧ n ∈ S
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/GiugaSequences.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/GiugaSequences.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/GiugaSequences.lean)
