---
declaration: theorem
origin: cited
lean: Erdos663.erdos_663, Erdos663.erdos_663.variants.growing_k
statement: formalized
---

# Erdős Problem 663

> *References:*
> - [erdosproblems.com/663](https://www.erdosproblems.com/663)
> - [BEGL96] Burr, S. A., Erdős, P., Graham, R. L., and Li, W. W.-C.,
>   *Complete sequences of sets of integer powers*. Acta Arith. (1996), 133–138.
> - [Er97e] Erdős, Paul, *Some of my favourite unsolved problems*.
>   Math. Japon. (1997), 527–537.

*Quoted from [FormalConjectures/ErdosProblems/663.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/663.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/663](https://www.erdosproblems.com/663).

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 1 test statement, counted here but not shown.

## `Erdos663.erdos_663`

Open: stated without proof.

> Let $k \geq 2$, and let $q(n,k)$ denote the least prime which does not divide
> $\prod_{1 \leq i \leq k}(n+i)$. Is it true that, if $k$ is fixed and $n$ is sufficiently
> large, then $q(n,k) < (1+o(1))\log n$?

```lean
theorem erdos_663 : ∀ k ≥ 2, ∃ error : ℕ → ℝ,
    error =o[atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ n in atTop,
      let P : ℕ := ∏ i ∈ Finset.Icc 1 k, (n + i)
      ∃ q : ℕ, q.Prime ∧ ¬ q ∣ P ∧ (∀ p : ℕ, p.Prime → ¬ p ∣ P → q ≤ p) ∧
        (q : ℝ) < (1 + error n) * Real.log n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/663.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/663.lean#L43).

## `Erdos663.erdos_663.variants.growing_k`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000156&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000156&version=1).

> The stronger conjecture is that $q(n,k(n))<(1+o(1))\log n$ whenever
> $k(n)=o(\log n)$ and $k(n)\geq 2$ for all sufficiently large $n$.
>
> Nicolas Fernando Martini disproved this variant (Palomar PALOMAR-2026-12-19-000156, v1).
> With $k(n) = \max(2, \lfloor 30 \log n / \log \log n \rfloor)$, there are arbitrarily large $n$
> for which every prime not dividing $\prod_{1 \leq i \leq k(n)} (n + i)$ exceeds $2 \log n$.

```lean
theorem erdos_663.variants.growing_k :
    ¬ ∀ k : ℕ → ℕ, (∀ᶠ n in atTop, 2 ≤ k n) →
      (fun n ↦ (k n : ℝ)) =o[atTop] (fun n ↦ Real.log n) →
        ∃ error : ℕ → ℝ, error =o[atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ n in atTop,
          let P : ℕ := ∏ i ∈ Finset.Icc 1 (k n), (n + i)
          ∃ q : ℕ, q.Prime ∧ ¬ q ∣ P ∧ (∀ p : ℕ, p.Prime → ¬ p ∣ P → q ≤ p) ∧
            (q : ℝ) < (1 + error n) * Real.log n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/663.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/663.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/663.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/663.lean)
- [erdosproblems.com/663](https://www.erdosproblems.com/663)
