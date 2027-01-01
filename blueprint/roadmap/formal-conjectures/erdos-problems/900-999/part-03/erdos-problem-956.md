---
declaration: theorem
origin: cited
lean: Erdos956.erdos_956, Erdos956.erdos_956.variants.omega_four_thirds, Erdos956.erdos_956.variants.eventual_two_fifths, Erdos956.erdos_956.variants.erdos_pach_upper, Erdos956.erdos_956.variants.valtr_theta
statement: formalized
---

# Erdős Problem 956

> *References:*
> - [erdosproblems.com/956](https://www.erdosproblems.com/956)
> - [ErPa90] Erdős, P. and Pach, J., *Variations on the theme of repeated distances*. Combinatorica
>   **10** (1990), 261-269.
> - [Va05] Valtr, P., *The unit-distance problem for convex sets*. Oberwolfach Report 17/2005,
>   985-986.
> - [Ch26] Chojecki, P., *Erdős Problem 956*.
>   [ulam.ai/research/erdos956.pdf](https://www.ulam.ai/research/erdos956.pdf) (April 2026).
> - [PALOMAR-2026-10-04-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1)

*Quoted from [FormalConjectures/ErdosProblems/956.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/956](https://www.erdosproblems.com/956).

The file states 5 research or textbook statements: 5 solved. It also has 2 test statements, counted here but not shown.

## `Erdos956.erdos_956`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1).

> Let $h(n)$ be the maximal number of unit distances between $n$ pairwise disjoint translates of a
> compact convex set $C \subset \mathbb{R}^2$. Does there exist a constant $c > 0$ such that
> $h(n) > n^{1+c}$ for all sufficiently large $n$?
>
> The compact convex body $C$ may depend on $n$. Erdős and Pach [ErPa90] proved the upper bound
> $h(n) = O(n^{4/3})$ and posed this superlinear lower-bound question. The answer is yes: Valtr
> [Va05] announced the matching growth exponent $h(n) = \Theta(n^{4/3})$, and Chojecki [Ch26] gave
> an explicit Euclidean parabolic-cap construction.

```lean
theorem erdos_956 :
    ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in atTop, (n : ℝ) ^ (1 + c) < (h n : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/956.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean#L94).

## `Erdos956.erdos_956.variants.omega_four_thirds`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1).

> Explicit $\Omega(n^{4/3})$ lower bound: for all $n \ge 80$, $\frac{1}{26} n^{4/3} < h(n)$.
> Constructed via a centrally symmetric signed parabolic cap and a
> four-layer rectangular grid of disjoint translates.

```lean
theorem erdos_956.variants.omega_four_thirds :
    ∀ n : ℕ, 80 ≤ n → (1 / 26 : ℝ) * (n : ℝ) ^ ((4 : ℝ) / 3) < (h n : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/956.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean#L104).

## `Erdos956.erdos_956.variants.eventual_two_fifths`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-04-000008&version=1).

> Sharper eventual $\Omega(n^{4/3})$ lower bound: for all sufficiently large $n$ (in fact for all
> $n \ge 204{,}525{,}328$), $\frac{2}{5} n^{4/3} < h(n)$, obtained from
> the four-layer signed parabolic grid bound
> $h(48q^3 + 16q^2 + 12q + 4) \ge 72q^4 + 32q^3 + 24q^2 + 13q + 3$.

```lean
theorem erdos_956.variants.eventual_two_fifths :
    ∀ᶠ n : ℕ in atTop, (2 / 5 : ℝ) * (n : ℝ) ^ ((4 : ℝ) / 3) < (h n : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/956.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean#L115).

## `Erdos956.erdos_956.variants.erdos_pach_upper`

Solved: stated here without proof.

> Erdős and Pach [ErPa90] proved the upper bound $h(n) = O(n^{4/3})$.

```lean
theorem erdos_956.variants.erdos_pach_upper :
    (fun n : ℕ ↦ (h n : ℝ)) =O[atTop] fun n : ℕ ↦ (n : ℝ) ^ ((4 : ℝ) / 3)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/956.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean#L123).

## `Erdos956.erdos_956.variants.valtr_theta`

Proved here.

> Combining the Erdős–Pach upper bound [ErPa90] (`erdos_956.variants.erdos_pach_upper`) with the
> $\Omega(n^{4/3})$ lower bound [Va05, Ch26] (`erdos_956.variants.eventual_two_fifths`) gives
> $h(n) = \Theta(n^{4/3})$.

```lean
theorem erdos_956.variants.valtr_theta :
    (fun n : ℕ ↦ (h n : ℝ)) =Θ[atTop] fun n : ℕ ↦ (n : ℝ) ^ ((4 : ℝ) / 3)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/956.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean#L133).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/956.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/956.lean)
- [erdosproblems.com/956](https://www.erdosproblems.com/956)
