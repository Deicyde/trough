---
declaration: theorem
origin: cited
lean: Erdos1052.erdos_1052, Erdos1052.even_of_isUnitaryPerfect, Erdos1052.erdos_1052.variants.subbarao_warren
statement: formalized
---

# Erdős Problem 1052

> *References:*
> - [erdosproblems.com/1052](https://www.erdosproblems.com/1052)
> - [SuWa66] Subbarao, M. V. and Warren, L. J., *Unitary perfect numbers*.
>   Canad. Math. Bull. 9 (1966), 147–153.

*Quoted from [FormalConjectures/ErdosProblems/1052.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1052.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1052](https://www.erdosproblems.com/1052).

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 5 test statements, counted here but not shown.

## `Erdos1052.erdos_1052`

Open: stated without proof.

> Are there only finitely many unitary perfect numbers?

```lean
theorem erdos_1052 :
    {n | IsUnitaryPerfect n}.Finite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1052.lean#L45).

## `Erdos1052.even_of_isUnitaryPerfect`

Solved: stated here; a Lean proof is at [https://github.com/mzhorvath1/formal-conjectures/blob/b70a2ddf5e55f743aac9d4f4a907786b39bc9807/FormalConjectures/ErdosProblems/1052.lean#L46](https://github.com/mzhorvath1/formal-conjectures/blob/b70a2ddf5e55f743aac9d4f4a907786b39bc9807/FormalConjectures/ErdosProblems/1052.lean#L46).

> All unitary perfect numbers are even.
>
> Formal proof linked here provided by AlphaProof.

```lean
theorem even_of_isUnitaryPerfect (n : ℕ) (hn : IsUnitaryPerfect n) : Even n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1052.lean#L56).

## `Erdos1052.erdos_1052.variants.subbarao_warren`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000058&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000058&version=1).

> Subbarao and Warren [SuWa66] classified all unitary perfect numbers $n$ with $2$-adic valuation
> $v_2(n) \le 2$, proving that $6$, $60$, and $90$ are the only such unitary perfect numbers.

```lean
theorem erdos_1052.variants.subbarao_warren (n : ℕ) :
    (IsUnitaryPerfect n ∧ n.factorization 2 ≤ 2) ↔ n ∈ ({6, 60, 90} : Set ℕ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1052.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1052.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1052.lean)
- [erdosproblems.com/1052](https://www.erdosproblems.com/1052)
