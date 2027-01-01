---
declaration: theorem
origin: cited
lean: Erdos833.erdos_833
statement: formalized
---

# Erdős Problem 833

> *References:*
> - [erdosproblems.com/833](https://www.erdosproblems.com/833)
> - [ErLo75] Erdős, P. and Lovász, L., Problems and results on {$3$}-chromatic hypergraphs and some
>   related questions. (1975), 609--627.

*Quoted from [FormalConjectures/ErdosProblems/833.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/833.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/833](https://www.erdosproblems.com/833).

The file states 1 research or textbook statement: 1 solved.

## `Erdos833.erdos_833`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000163](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000163).

> Does there exist an absolute constant $c>0$ such that, for all $r\geq 2$, in any $r$-uniform
> hypergraph with chromatic number $3$ there is a vertex contained in at least $(1+c)^r$ many edges?
>
> This was solved by Erdős and Lovász [ErLo75], who proved in particular that there is a vertex
> contained in at least $\frac{2^{r-1}}{4r}$ many edges.

```lean
theorem erdos_833 :
    ∃ c : ℝ, 0 < c ∧ ∀ r : ℕ, 2 ≤ r →
    ∀ (n : ℕ) (H : Finset (Finset (Fin n))),
      H.IsUniform r → H.HasHypergraphChromaticNumber 3 →
        ∃ v : Fin n, (1 + c) ^ r ≤ (H.hypergraphDegree v : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/833.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/833.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/833.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/833.lean)
- [erdosproblems.com/833](https://www.erdosproblems.com/833)
