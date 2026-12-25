---
declaration: theorem
origin: cited
lean: Erdos222.sumTwoSq_gap_le, Erdos222.sumTwoSq_gap_isBigO, Erdos222.sumTwoSq_gap_unbounded, Erdos222.richards_lower_bound
statement: formalized
---

# Erdős Problem 222: gaps between sums of two squares

> Find good upper and lower bounds for the gaps between consecutive sums of two squares.
> The sharp bounds remain open; the statements below record known partial results.
>
> *References:*
> - [Erdős Problem 222](https://www.erdosproblems.com/222)
> - [BaCh47] R. P. Bambah and S. Chowla, *On numbers which can be expressed as a sum of two squares*.
>   Proc. Nat. Inst. Sci. India (1947), 101–103.
> - [Ri82] I. Richards, *On the gaps between numbers which are sums of two squares*.
>   Adv. Math. 46 (1982), 1–2. [DOI](https://doi.org/10.1016/0001-8708(82)90051-2).

*Quoted from [FormalConjectures/ErdosProblems/222.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/222.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/222](https://www.erdosproblems.com/222).

The file states 4 research or textbook statements: 4 solved.

## `Erdos222.sumTwoSq_gap_le`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000256](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000256).

> An explicit version of the Bambah–Chowla upper bound:
> $n_{k+1} - n_k \le 2 + (64(n_k + 1))^{1/4}$.

```lean
theorem sumTwoSq_gap_le (k : ℕ) :
    ((sumTwoSq (k + 1) : ℝ) - sumTwoSq k) ≤ 2 + (64 * ((sumTwoSq k : ℝ) + 1)) ^ (1 / 4 : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/222.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/222.lean#L51).

## `Erdos222.sumTwoSq_gap_isBigO`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000256](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000256).

> **Bambah–Chowla** (1947): $n_{k+1} - n_k \ll n_k^{1/4}$.

```lean
theorem sumTwoSq_gap_isBigO :
    (fun k => ((sumTwoSq (k + 1) : ℝ) - sumTwoSq k)) =O[atTop]
      fun k => ((sumTwoSq k : ℝ)) ^ (1 / 4 : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/222.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/222.lean#L58).

## `Erdos222.sumTwoSq_gap_unbounded`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000256](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000256).

> The gaps `n_{k+1} - n_k` between consecutive sums of two squares are unbounded.

```lean
theorem sumTwoSq_gap_unbounded (L : ℕ) : ∃ k, L ≤ sumTwoSq (k + 1) - sumTwoSq k
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/222.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/222.lean#L66).

## `Erdos222.richards_lower_bound`

Solved: stated here without proof.

> Richards' logarithmic lower bound: for every real $c < 1/4$, there are arbitrarily large
> indices $k$ at which the gap is at least $c \log n_k$.

```lean
theorem richards_lower_bound :
    ∀ c : ℝ, c < 1 / 4 →
      ∃ᶠ k in atTop, c * Real.log (sumTwoSq k) ≤ (sumTwoSq (k + 1) : ℝ) - sumTwoSq k
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/222.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/222.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/222.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/222.lean)
- [erdosproblems.com/222](https://www.erdosproblems.com/222)
