---
declaration: theorem
origin: cited
lean: Erdos936.erdos_936.variants.two_pow_add_one, Erdos936.erdos_936.variants.two_pow_sub_one, Erdos936.erdos_936.variants.factorial_add_one, Erdos936.erdos_936.variants.factorial_sub_one, Erdos936.erdos_936.variants.two_pow_sub_one_of_abc, Erdos936.erdos_936.variants.factorial_add_one_of_abc, Erdos936.erdos_936.variants.factorial_sub_one_of_abc
statement: formalized
---

# Erdős Problem 936

> *References:*
> - [erdosproblems.com/936](https://www.erdosproblems.com/936)
> - [Cr20] P. A. CrowdMath, [Applications of the abc conjecture to powerful numbers](https://arxiv.org/abs/2005.07321).
> - [CuPa16] D. Cushing and J. E. Pascoe, [Powerful numbers and the ABC-conjecture](https://arxiv.org/abs/1611.01192).

*Quoted from [FormalConjectures/ErdosProblems/936.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/936](https://www.erdosproblems.com/936).

The file states 7 research or textbook statements: 4 open and 3 solved.

## `Erdos936.erdos_936.variants.two_pow_add_one`

Open: stated without proof.

> Is $2^n + 1$ powerful for finitely many $n$?

```lean
theorem erdos_936.variants.two_pow_add_one :
   EventuallyNotPowerful (2 ^ · + 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L42).

## `Erdos936.erdos_936.variants.two_pow_sub_one`

Open: stated without proof.

> Is $2^n - 1$ powerful for finitely many $n$?

```lean
theorem erdos_936.variants.two_pow_sub_one :
   EventuallyNotPowerful (2 ^ · - 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L48).

## `Erdos936.erdos_936.variants.factorial_add_one`

Open: stated without proof.

> Is $n! + 1$ powerful for finitely many $n$?

```lean
theorem erdos_936.variants.factorial_add_one :
   EventuallyNotPowerful (·! + 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L54).

## `Erdos936.erdos_936.variants.factorial_sub_one`

Open: stated without proof.

> Is $n! - 1$ powerful for finitely many $n$?

```lean
theorem erdos_936.variants.factorial_sub_one :
   EventuallyNotPowerful (·! - 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L60).

## `Erdos936.erdos_936.variants.two_pow_sub_one_of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000038&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000038&version=1).

> Assuming the $abc$ conjecture, CrowdMath [Cr20] proved that $2^n - 1$ is powerful for
> only finitely many $n$. See `AbcCond.Erdos936.erdos_936_two_pow_sub_one_of_abc` in the
> linked project's `Derivations.lean`.

```lean
theorem erdos_936.variants.two_pow_sub_one_of_abc
    (habc : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (((a * b * c).primeFactors.prod id : ℕ) : ℝ) ^ (1 + ε)) :
    EventuallyNotPowerful (2 ^ · - 1)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L71).

## `Erdos936.erdos_936.variants.factorial_add_one_of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000038&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000038&version=1).

> Assuming the $abc$ conjecture, Cushing and Pascoe [CuPa16] proved that $n! + 1$ is powerful for
> only finitely many $n$. See `AbcCond.Erdos936.erdos_936_factorial_add_one_of_abc` in the
> linked project's `Derivations.lean`.

```lean
theorem erdos_936.variants.factorial_add_one_of_abc
    (habc : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (((a * b * c).primeFactors.prod id : ℕ) : ℝ) ^ (1 + ε)) :
    EventuallyNotPowerful (·! + 1)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L85).

## `Erdos936.erdos_936.variants.factorial_sub_one_of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000038&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000038&version=1).

> Assuming the $abc$ conjecture, Cushing and Pascoe [CuPa16] proved that $n! - 1$ is powerful for
> only finitely many $n$. See `AbcCond.Erdos936.erdos_936_factorial_sub_one_of_abc` in the
> linked project's `Derivations.lean`.

```lean
theorem erdos_936.variants.factorial_sub_one_of_abc
    (habc : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (((a * b * c).primeFactors.prod id : ℕ) : ℝ) ^ (1 + ε)) :
    EventuallyNotPowerful (·! - 1)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/936.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean#L99).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/936.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/936.lean)
- [erdosproblems.com/936](https://www.erdosproblems.com/936)
