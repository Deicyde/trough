---
declaration: theorem
origin: cited
lean: Erdos1052.erdos_1052, Erdos1052.even_of_isUnitaryPerfect, Erdos1052.erdos_1052.variants.subbarao_warren, Erdos1052.erdos_1052.variants.v2_le_six
statement: formalized
---

# Erdős Problem 1052

> *References:*
> - [erdosproblems.com/1052](https://www.erdosproblems.com/1052)
> - [SuWa66] Subbarao, M. V. and Warren, L. J., *Unitary perfect numbers*.
>   Canad. Math. Bull. 9 (1966), 147–153.
> - [Su70] Subbarao, M. V.,
>   [*Are there an infinity of unitary perfect numbers?*](https://www.math.ualberta.ca/~subbarao/documents/1970Infinity.pdf)
>   Amer. Math. Monthly 77 (1970), 389–390.
> - [SCNW72] Subbarao, M. V., Cook, T. J., Newberry, R. S. and Weber, J. M.,
>   [*On unitary perfect numbers*](https://www.math.ualberta.ca/~subbarao/documents/Subbarao_Cook_Newberry_Weber1972.pdf).
>   Delta 3 (1972), no. 1, 22–26.

*Quoted from [FormalConjectures/ErdosProblems/1052.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1052.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1052](https://www.erdosproblems.com/1052).

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 5 test statements, counted here but not shown.

## `Erdos1052.erdos_1052`

Open: stated without proof.

> Are there only finitely many unitary perfect numbers?

```lean
theorem erdos_1052 :
    {n | IsUnitaryPerfect n}.Finite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1052.lean#L51).

## `Erdos1052.even_of_isUnitaryPerfect`

Solved: stated here; a Lean proof is at [https://github.com/mzhorvath1/formal-conjectures/blob/b70a2ddf5e55f743aac9d4f4a907786b39bc9807/FormalConjectures/ErdosProblems/1052.lean#L46](https://github.com/mzhorvath1/formal-conjectures/blob/b70a2ddf5e55f743aac9d4f4a907786b39bc9807/FormalConjectures/ErdosProblems/1052.lean#L46).

> All unitary perfect numbers are even.
>
> Formal proof linked here provided by AlphaProof.

```lean
theorem even_of_isUnitaryPerfect (n : ℕ) (hn : IsUnitaryPerfect n) : Even n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1052.lean#L62).

## `Erdos1052.erdos_1052.variants.subbarao_warren`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000058&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000058&version=1).

> Subbarao and Warren [SuWa66] classified all unitary perfect numbers $n$ with $2$-adic valuation
> $v_2(n) \le 2$, proving that $6$, $60$, and $90$ are the only such unitary perfect numbers.

```lean
theorem erdos_1052.variants.subbarao_warren (n : ℕ) :
    (IsUnitaryPerfect n ∧ n.factorization 2 ≤ 2) ↔ n ∈ ({6, 60, 90} : Set ℕ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1052.lean#L72).

## `Erdos1052.erdos_1052.variants.v2_le_six`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000118&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000118&version=1).

> Subbarao and Warren [SuWa66] proved that $6$, $60$, $90$ and
> $87360 = 2^6 \cdot 3 \cdot 5 \cdot 7 \cdot 13$ are the only unitary perfect numbers $n$ with
> $v_2(n) \le 6$. Their result is stated in full in [SCNW72, Theorem 1], where parts (2), (3), (5)
> and (7) are the cases needed here, and in [Su70, Theorem A]. Subbarao, Cook, Newberry and Weber
> [SCNW72, Theorem 2] also excluded $v_2(n) = 8, 9, 10$.

```lean
theorem erdos_1052.variants.v2_le_six (n : ℕ) :
    (IsUnitaryPerfect n ∧ n.factorization 2 ≤ 6) ↔ n ∈ ({6, 60, 90, 87360} : Set ℕ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1052.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1052.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1052.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1052.lean)
- [erdosproblems.com/1052](https://www.erdosproblems.com/1052)
