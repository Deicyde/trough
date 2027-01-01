---
declaration: theorem
origin: cited
lean: Erdos588.erdos_588, Erdos588.erdos_588.variants.trivial_upper, Erdos588.erdos_588.variants.sylvester, Erdos588.erdos_588.variants.three_lower, Erdos588.erdos_588.variants.three_not_isLittleO, Erdos588.erdos_588.variants.karteszi, Erdos588.erdos_588.variants.grunbaum, Erdos588.erdos_588.variants.solymosi_stojakovic, Erdos588.erdos_588.variants.grunbaum_order
statement: formalized
---

# Erdős Problem 588

> *References:*
> - [erdosproblems.com/588](https://www.erdosproblems.com/588)
> - [BGS74] Burr, Stefan A. and Grünbaum, Branko and Sloane, N. J. A., *The orchard problem*.
>   Geometriae Dedicata (1974), 397-424.
> - [Er84] Erdős, P., *Research problems*. Period. Math. Hungar. (1984), 101-103.
> - [FuPa84] Füredi, Z. and Palásti, I., *Arrangements of lines with a large number of
>   triangles*. Proc. Amer. Math. Soc. (1984), 561-566.
> - [Gr76] Grünbaum, Branko, *New views on some old questions of combinatorial geometry*.
>   Colloquio Internazionale sulle Teorie Combinatorie (Roma, 1973), Tomo I (1976), 451-468.
> - [Ka63] Kárteszi, F., *Sylvester egy tételéről és Erdős egy sejtéséről*. Matematikai Lapok
>   (1963), 3-10.
> - [SoSt13] Solymosi, József and Stojaković, Miloš, *Many collinear $k$-tuples with no $k+1$
>   collinear points*. Discrete Comput. Geom. (2013), 811-820.
> - [To26] Tokengrinder, *Erdős 588 on lines containing exactly $k$ points in the real plane* (2026).
>   [Lean 4](https://github.com/tokengr1nder/Erdos588/tree/aebd8ab627eee5789942ed4939baf9f8d441126b).

*Quoted from [FormalConjectures/ErdosProblems/588.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/588](https://www.erdosproblems.com/588).

The file states 9 research or textbook statements: 8 solved and 1 textbook result.

## `Erdos588.erdos_588`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000143](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000143).

> Let $f_k(n)$ be minimal such that if $n$ points in $\mathbb{R}^2$ have no $k+1$ points on a line
> then there must be at most $f_k(n)$ many lines containing at least $k$ points. Is it true that
>
> $$f_k(n) = o(n^2)$$
>
> for $k \geq 4$?
>
> The case $k = 4$ is Erdős Problem 101. The restriction $k \geq 4$ is needed: see
> `Erdos588.erdos_588.variants.three_not_isLittleO`.
>
> The bound is proved in Lean for every fixed $k \geq 4$ in [To26].

```lean
theorem erdos_588 :
    ∀ k : ℕ, 4 ≤ k →
      (fun n : ℕ ↦ (numLinesWithPointsMax k n : ℝ)) =o[atTop] (fun n : ℕ ↦ (n : ℝ) ^ 2)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L71).

## `Erdos588.erdos_588.variants.trivial_upper`

Textbook result, stated without proof. A Lean proof is at [https://github.com/veljjanoski/formal-conjectures-proofs/blob/a199537b29d77124f8e1ea0d816a881e96f0cc0f/FcProofs/Erdos588.lean#L81](https://github.com/veljjanoski/formal-conjectures-proofs/blob/a199537b29d77124f8e1ea0d816a881e96f0cc0f/FcProofs/Erdos588.lean#L81).

> The trivial upper bound, by counting pairs of points: for $k \geq 2$,
>
> $$f_k(n) \cdot k(k-1) \leq n(n-1).$$

```lean
theorem erdos_588.variants.trivial_upper (k n : ℕ) (hk : 2 ≤ k) :
    numLinesWithPointsMax k n * (k * (k - 1)) ≤ n * (n - 1)
```

Category `textbook`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L82).

## `Erdos588.erdos_588.variants.sylvester`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000054).

> Sylvester showed (see [BGS74]) that
>
> $$f_3(n) = \frac{n^2}{6} + O(n).$$
>
> The upper bound $f_3(n) \leq n(n-1)/6$ is `Erdos588.erdos_588.variants.trivial_upper` with
> $k = 3$. The lower bound comes from a construction on a cubic curve.

```lean
theorem erdos_588.variants.sylvester :
    (fun n : ℕ ↦ (numLinesWithPointsMax 3 n : ℝ) - (n : ℝ) ^ 2 / 6) =O[atTop]
      (fun n : ℕ ↦ (n : ℝ))
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L96).

## `Erdos588.erdos_588.variants.three_lower`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000054).

> Burr, Grünbaum, and Sloane [BGS74] and Füredi and Palásti [FuPa84] gave constructions which
> show that
>
> $$f_3(n) \geq \left(\frac{1}{6} + o(1)\right) n^2.$$

```lean
theorem erdos_588.variants.three_lower :
    ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      (1 / 6 - ε) * (n : ℝ) ^ 2 ≤ (numLinesWithPointsMax 3 n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L109).

## `Erdos588.erdos_588.variants.three_not_isLittleO`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000054).

> The restriction to $k \geq 4$ in `Erdos588.erdos_588` is necessary: $f_3(n)$ is not $o(n^2)$.
> This follows from `Erdos588.erdos_588.variants.sylvester`.

```lean
theorem erdos_588.variants.three_not_isLittleO :
    ¬ (fun n : ℕ ↦ (numLinesWithPointsMax 3 n : ℝ)) =o[atTop] (fun n : ℕ ↦ (n : ℝ) ^ 2)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L121).

## `Erdos588.erdos_588.variants.karteszi`

Solved: stated here without proof.

> Kárteszi [Ka63] proved that for $k \geq 4$,
>
> $$f_k(n) \gg_k n \log n,$$
>
> resolving a conjecture of Erdős that $f_k(n)/n \to \infty$.

```lean
theorem erdos_588.variants.karteszi :
    ∀ k : ℕ, 4 ≤ k → ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      c * (n : ℝ) * Real.log (n : ℝ) ≤ (numLinesWithPointsMax k n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L131).

## `Erdos588.erdos_588.variants.grunbaum`

Solved: stated here without proof.

> Grünbaum [Gr76] proved that for $k \geq 4$,
>
> $$f_k(n) \gg_k n^{1 + \frac{1}{k-2}}.$$

```lean
theorem erdos_588.variants.grunbaum :
    ∀ k : ℕ, 4 ≤ k → ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      c * (n : ℝ) ^ (1 + 1 / ((k : ℝ) - 2)) ≤ (numLinesWithPointsMax k n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L141).

## `Erdos588.erdos_588.variants.solymosi_stojakovic`

Solved: stated here without proof.

> Solymosi and Stojaković [SoSt13] proved that for $k \geq 4$,
>
> $$f_k(n) \gg_k n^{2 - O_k(1/\sqrt{\log n})}.$$

```lean
theorem erdos_588.variants.solymosi_stojakovic :
    ∀ k : ℕ, 4 ≤ k → ∃ c > (0 : ℝ), ∃ C > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      c * (n : ℝ) ^ (2 - C / Real.sqrt (Real.log (n : ℝ))) ≤
        (numLinesWithPointsMax k n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 151](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L151).

## `Erdos588.erdos_588.variants.grunbaum_order`

Solved: stated here without proof.

> Erdős speculated that Grünbaum's bound $n^{1 + \frac{1}{k-2}}$ may be the correct order of
> magnitude of $f_k(n)$ for $k \geq 4$. This is false: by
> `Erdos588.erdos_588.variants.solymosi_stojakovic` [SoSt13], for every $k \geq 4$ we have
> $f_k(n) \neq O(n^{1 + \frac{1}{k-2}})$.

```lean
theorem erdos_588.variants.grunbaum_order :
    ∀ k : ℕ, 4 ≤ k →
      ¬ (fun n : ℕ ↦ (numLinesWithPointsMax k n : ℝ)) =O[atTop]
        (fun n : ℕ ↦ (n : ℝ) ^ (1 + 1 / ((k : ℝ) - 2)))
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/588.lean, line 164](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean#L164).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/588.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/588.lean)
- [erdosproblems.com/588](https://www.erdosproblems.com/588)
