---
declaration: theorem
origin: cited
lean: Erdos1101.erdos_1101.parts.i, Erdos1101.erdos_1101.parts.ii
statement: formalized
---

# Erdős Problem 1101

> *References:*
> - [erdosproblems.com/1101](https://www.erdosproblems.com/1101)
> - [Palomar] [PALOMAR-2026-12-05-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000020),
>   *Elementary Proof of Erdős Problem #1101, Part 2 (Good Sequences with Sub-Exponential Growth)*
>   (2026).

*Quoted from [FormalConjectures/ErdosProblems/1101.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1101.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1101](https://www.erdosproblems.com/1101).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos1101.erdos_1101.parts.i`

Open: stated without proof.

> 1. There is NO good sequence with polynomial growth.

```lean
theorem erdos_1101.parts.i :
    ¬ ∃ u, IsGood u ∧ ∃ k : ℕ, (fun n => (u n : ℝ)) =O[atTop] (fun n => (n : ℝ) ^ k)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1101.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1101.lean#L65).

## `Erdos1101.erdos_1101.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000020).

> 2. There is a good sequence with sub-exponential growth.

```lean
theorem erdos_1101.parts.ii :
    ∃ u, IsGood u ∧ (fun n => Real.log (u n : ℝ)) =o[atTop] (fun n => (n : ℝ))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1101.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1101.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1101.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1101.lean)
- [erdosproblems.com/1101](https://www.erdosproblems.com/1101)
