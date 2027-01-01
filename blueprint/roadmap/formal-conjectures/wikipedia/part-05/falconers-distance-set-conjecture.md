---
declaration: lemma
origin: cited
lean: Falconer.falconer_conjecture_two, Falconer.falconer_conjecture, Falconer.falconer_conjecture_two.variants.main_target, Falconer.falconer_conjecture.variants.all_dimensions
statement: formalized
---

# Falconer's distance set conjecture

> If $d \ge 2$ and $E \subseteq \mathbb{R}^d$ is compact with $\dim_H E > \frac{d}{2}$, then the
> distance set
>
> $$\{ |x - y| \mid x, y \in E \}$$
>
> has positive Lebesgue measure. The restriction $d \ge 2$ is needed; see `falconer_conjecture`.
>
> ## References
>
> * [K. Falconer, *On the Hausdorff dimensions of distance sets*](https://doi.org/10.1112/S0025579300010998)
> * [Wikipedia, *Falconer's conjecture*](https://en.wikipedia.org/wiki/Falconer%27s_conjecture)
> * [OAI26a] OpenAI, *The Falconer distance conjecture in all dimensions*.
>   OpenAI Math Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf

*Quoted from [FormalConjectures/Wikipedia/Falconer.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Falconer.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 solved. It also has 2 test statements, counted here but not shown.

## `Falconer.falconer_conjecture_two`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/MeasureTheory/Falconer/Main.lean#L50](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/MeasureTheory/Falconer/Main.lean#L50).

> Falconer's distance set conjecture, $d = 2$ case.
>
> This was proved by an internal OpenAI model in September 2026 [OAI26a]; see the linked Lean
> proof. The linked statement is `falconer_conjecture_two.variants.main_target`; see
> `falconer_conjecture_two_of_main_target`.

```lean
lemma falconer_conjecture_two (E : Set <| ℝ²) (hc : IsCompact E) (hd : 2 < 2 * dimH E ) :
    0 < volume (image2 dist E E)
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md), [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Wikipedia/Falconer.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Falconer.lean#L53).

## `Falconer.falconer_conjecture`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/MeasureTheory/Falconer/Campaign123PlanarFurstenbergProof.lean#L47](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/MeasureTheory/Falconer/Campaign123PlanarFurstenbergProof.lean#L47).

> Falconer's distance set conjecture in dimension $d \ge 2$.
>
> The hypothesis $2 \le d$ excludes a degenerate case: the conclusion is false for $d = 1$.
> The base-$7$ Cantor set $E = \{\sum_{n \ge 1} a_n 7^{-n} : a_n \in \{0, 1, 2\}\}$ is compact
> with $\dim_H E = \log 3 / \log 7 > 1/2$, but $E - E$ has digits in $\{-2, \dots, 2\}$, so
> after fixing $n$ digits it is covered by $5^n$ intervals of length $\frac{2}{3} 7^{-n}$ and is
> therefore null; its distance set is the image of $E - E$ under $|\cdot|$ and is null too.
>
> This was proved by an internal OpenAI model in September 2026 [OAI26a]; see the linked Lean
> proof. The linked statement is `falconer_conjecture.variants.all_dimensions`; see
> `falconer_conjecture_of_all_dimensions`.

```lean
lemma falconer_conjecture (d : ℕ) (h2d : 2 ≤ d) (E : Set <| ℝ^d) (hc : IsCompact E)
    (hd : d < 2 * dimH E) :
    0 < volume (image2 dist E E)
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md), [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Wikipedia/Falconer.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Falconer.lean#L70).

## `Falconer.falconer_conjecture_two.variants.main_target`

Solved: stated here without proof.

> The statement of the linked Lean proof of `falconer_conjecture_two`, with its definitions
> unfolded: the hypothesis is $\dim_H E > 1$ and the distance set is written out.

```lean
theorem falconer_conjecture_two.variants.main_target :
    ∀ E : Set (EuclideanSpace ℝ (Fin 2)), IsCompact E → 1 < dimH E →
      0 < volume {r : ℝ | ∃ x ∈ E, ∃ y ∈ E, dist x y = r}
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md), [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Wikipedia/Falconer.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Falconer.lean#L77).

## `Falconer.falconer_conjecture.variants.all_dimensions`

Solved: stated here without proof.

> The statement of the linked Lean proof of `falconer_conjecture`: the hypothesis is
> $\dim_H E > d / 2$ and the distance set is written out.

```lean
theorem falconer_conjecture.variants.all_dimensions :
    ∀ (d : ℕ), 2 ≤ d → ∀ E : Set (EuclideanSpace ℝ (Fin d)), IsCompact E →
      (d : ℝ≥0∞) / 2 < dimH E →
        0 < volume {r : ℝ | ∃ x ∈ E, ∃ y ∈ E, dist x y = r}
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md), [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Wikipedia/Falconer.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Falconer.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Falconer.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Falconer.lean)
- [K. Falconer, *On the Hausdorff dimensions of distance sets*](https://doi.org/10.1112/S0025579300010998)
