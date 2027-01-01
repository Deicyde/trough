---
declaration: theorem
origin: cited
lean: Erdos1083.erdos_1083
statement: formalized
---

# Erdős Problem 1083

> *References:*
> - [erdosproblems.com/1083](https://www.erdosproblems.com/1083)
> - [APST04] Aronov, Boris and Pach, János and Sharir, Micha and Tardos, Gábor, *Distinct distances in
>   three and higher dimensions*. Combin. Probab. Comput. (2004), 283--293.
> - [CEGSW90] Clarkson, Kenneth L. and Edelsbrunner, Herbert and Guibas, Leonidas J. and Sharir, Micha
>   and Welzl, Emo, *Combinatorial complexity bounds for arrangements of curves and spheres*. Discrete
>   Comput. Geom. (1990), 99--160.
> - [Er46b] Erdős, P., *On sets of distances of {$n$} points*. Amer. Math. Monthly (1946), 248--250.
> - [SoVu08] Solymosi, József and Vu, Van H., *Near optimal bounds for the {E}rdős distinct distances
>   problem in high dimensions*. Combinatorica (2008), 113--125.
> - [OAI26] OpenAI, *The higher-dimensional Erdős distinct-distances conjecture*. OpenAI Math Release
>   preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf
> - [Xu26] Xu, Yao, *The higher-dimensional Erdős distinct-distances bound, in Lean 4* (2026).
>   https://github.com/cadamcat/distinct-distances-lean4/blob/88919b8137844c402935f0c6f2cb2ba082c054d7/DistinctDistances/Main.lean

*Quoted from [FormalConjectures/ErdosProblems/1083.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1083.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1083](https://www.erdosproblems.com/1083).

The file states 1 research or textbook statement: 1 open.

## `Erdos1083.erdos_1083`

Open: stated without proof.

> Let $d\geq 3$, and let $f_d(n)$ be the minimal $m$ such that every set of $n$ points in $\mathbb{R}^d$ determines at least $m$ distinct distances. Estimate $f_d(n)$ - in particular, is it true that
>
> $$f_d(n)=n^{\frac{2}{d}-o(1)}?$$
>
> OpenAI [OAI26, Theorem 1.1] gives a positive answer in an unrefereed preprint:
> $f_d(n) \ge c_d n^{2/d}$ for all $n \ge 2$. The integer grid $\{1, \dots, t\}^d$
> gives $f_d(n) \ll n^{2/d}$, since its squared distances are integers in
> $[1, d(t-1)^2]$. Xu [Xu26] gives a Lean proof of both bounds; it has no Palomar entry yet.

```lean
theorem erdos_1083 :
    ∀ d : ℕ, 3 ≤ d → ∃ o : ℕ → ℝ, o =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n : ℕ in atTop,
        (minimalDistinctDistances (ℝ^d) n : ℝ) = (n : ℝ) ^ ((2 : ℝ) / (d : ℝ) - o n)
```

Category `research open`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1083.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1083.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1083.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1083.lean)
- [erdosproblems.com/1083](https://www.erdosproblems.com/1083)
