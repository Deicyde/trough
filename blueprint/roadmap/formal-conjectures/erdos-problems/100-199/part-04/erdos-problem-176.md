---
declaration: theorem
origin: cited
lean: Erdos176.erdos_176_l_equals_2, Erdos176.erdos_176_l_equals_sqrtk
statement: formalized
---

# Erdős Problem 176

> *References:*
> - [erdosproblems.com/176](https://www.erdosproblems.com/176)
> - [Palomar cubic forcing bounds](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000047&version=1).
>
> The registered second-moment bounds give $N(k,2)\le50k^3$ for $k\ge2$.
> Taking $c^2=1-1/(2k)$ in the square-root bound and using integrality of the
> squared discrepancy gives $N(k,\sqrt{k})\le64k^5\le64^k$.

*Quoted from [FormalConjectures/ErdosProblems/176.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/176.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/176](https://www.erdosproblems.com/176).

The file states 2 research or textbook statements: 2 solved.

## `Erdos176.erdos_176_l_equals_2`

Solved: stated here without proof.

> Is $N(k,2)$ at most exponential in $k\ge2$? The registered cubic bound answers yes.

```lean
theorem erdos_176_l_equals_2 :
    ∃ C : ℕ, 1 < C ∧ ∀ k : ℕ, 2 ≤ k → ForcesDiscrepancy k 2 (C ^ k)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/176.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/176.lean#L46).

## `Erdos176.erdos_176_l_equals_sqrtk`

Solved: stated here without proof.

> Is $N(k,\sqrt{k})$ at most exponential in $k\ge1$? Integer-square rounding
> in the registered second-moment bound answers yes.

```lean
theorem erdos_176_l_equals_sqrtk :
    ∃ C : ℕ, 1 < C ∧ ∀ k : ℕ, 1 ≤ k →
      ForcesDiscrepancy k (Real.sqrt k) (C ^ k)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/176.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/176.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/176.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/176.lean)
- [erdosproblems.com/176](https://www.erdosproblems.com/176)
