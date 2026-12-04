---
declaration: theorem
origin: cited
lean: Erdos173.erdos_173, Erdos173.erdos_173.variants.right_triangle, Erdos173.erdos_173.variants.equilateral_exception
statement: formalized
---

# Erdős Problem 173

> *References:*
> - [erdosproblems.com/173](https://www.erdosproblems.com/173)
> - [Sh76] Shader, L. E., *All right triangles are Ramsey in $E^2$!*. J. Combin. Theory Ser. A
>   (1976), 385-389.
> - [Pl26] Plasma AI, *Every two-coloring of the plane misses at most one triangle, which is
>   equilateral*. [plasma-ai/erdos-173](https://github.com/plasma-ai/erdos-173) (2026).

*Quoted from [FormalConjectures/ErdosProblems/173.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/173.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/173](https://www.erdosproblems.com/173).

The file states 3 research or textbook statements: 3 solved.

## `Erdos173.erdos_173`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000008).

> In any $2$-colouring of $\mathbb{R}^2$, for all but at most one triangle $T$ (up to
> congruence), there is a monochromatic congruent copy of $T$.
>
> The colouring is arbitrary. No measurability is assumed. `≅` compares vertices with the same
> label, so the conclusion allows a relabelling `σ`.
>
> This is true [Pl26]: every non-equilateral triangle has a monochromatic congruent copy, and
> at most one equilateral triangle can be missed.

```lean
theorem erdos_173 : ∀ (c : ℝ² → Fin 2) (T₁ T₂ : Triangle ℝ ℝ²),
    ¬ HasMonochromaticCopy c T₁ → ¬ HasMonochromaticCopy c T₂ →
      ∃ σ : Equiv.Perm (Fin 3), T₁.points ∘ σ ≅ T₂.points
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [51 Geometry](../../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/173.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/173.lean#L58).

## `Erdos173.erdos_173.variants.right_triangle`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000008).

> Shader [Sh76] proved that in any $2$-colouring of $\mathbb{R}^2$, every right-angled triangle
> has a monochromatic congruent copy.

```lean
theorem erdos_173.variants.right_triangle (c : ℝ² → Fin 2) (T : Triangle ℝ ℝ²)
    (hT : ∠ (T.points 0) (T.points 1) (T.points 2) = Real.pi / 2) :
    HasMonochromaticCopy c T
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [51 Geometry](../../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/173.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/173.lean#L69).

## `Erdos173.erdos_173.variants.equilateral_exception`

Solved: stated here without proof.

> The exceptional triangle can exist: colouring the plane in alternating half-open strips of
> suitable width gives no monochromatic copy of some equilateral triangle.

```lean
theorem erdos_173.variants.equilateral_exception : ∃ (c : ℝ² → Fin 2) (T : Triangle ℝ ℝ²),
    dist (T.points 0) (T.points 1) = dist (T.points 1) (T.points 2) ∧
    dist (T.points 1) (T.points 2) = dist (T.points 2) (T.points 0) ∧
    ¬ HasMonochromaticCopy c T
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [51 Geometry](../../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/173.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/173.lean#L79).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/173.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/173.lean)
- [erdosproblems.com/173](https://www.erdosproblems.com/173)
