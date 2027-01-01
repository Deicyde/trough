---
declaration: theorem
origin: cited
lean: Erdos132.erdos_132.parts.i, Erdos132.erdos_132.parts.ii, Erdos132.erdos_132.variants.hopf_pannwitz, Erdos132.erdos_132.variants.second_distance, Erdos132.erdos_132.variants.four_points, Erdos132.erdos_132.variants.erdos_fishburn, Erdos132.erdos_132.variants.convex_position, Erdos132.erdos_132.variants.polynomial_count
statement: formalized
---

# Erdős Problem 132

> *References:*
> - [erdosproblems.com/132](https://www.erdosproblems.com/132)
> - [CDL25] F. Clemen, A. Dumitrescu, and D. Liu, On multiplicities of interpoint distances. arXiv:2505.04283 (2025).
> - [Er84c] Erdős, Paul, Some old and new problems in combinatorial geometry. Convexity and graph theory (Jerusalem, 1981) (1984), 129-136.
> - [Er97e] Erdős, Paul, Some of my favourite unsolved problems. Math. Japon. (1997), 527-537.
> - [ErFi95] Erdős, Paul and Fishburn, Peter C., Multiplicities of interpoint distances in finite planar sets. Discrete Appl. Math. (1995), 141--147.
> - [HoPa34] Hopf, H. and Pannwitz, E., Aufgabe 167. Jber. Deutsch. Math. Verein. (1934), 114.
> - J. Shi, [Rare Distances in Finite Planar Point Sets and Erdős Problem #132](https://github.com/shijc25/erdos-132/blob/v1.0.0/paper/main.pdf) (2026).

*Quoted from [FormalConjectures/ErdosProblems/132.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/132](https://www.erdosproblems.com/132).

The file states 8 research or textbook statements: 1 open and 7 solved.

## `Erdos132.erdos_132.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000044&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000044&version=1).

> Let $A\subset \mathbb{R}^2$ be a set of $n$ points. Must there be two distances which occur at
> least once but between at most $n$ pairs of points?
>
> Note: we restrict to $n \geq 5$ following [Er84c]; the statement is false for $n = 4$, as
> witnessed by two equilateral triangles of the same side-length glued together (see
> `erdos_132.variants.four_points`).

```lean
theorem erdos_132.parts.i : ∀ P : Finset ℝ², 5 ≤ P.card →
    2 ≤ (lowMultiplicityDistances P).ncard
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L68).

## `Erdos132.erdos_132.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000044&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000044&version=1).

> Must the number of such distances (occurring at least once but between at most $n$ pairs of
> points) $\to \infty$ as $n\to \infty$?

```lean
theorem erdos_132.parts.ii :
    Tendsto minLowMultiplicityDistances atTop atTop
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L77).

## `Erdos132.erdos_132.variants.hopf_pannwitz`

Solved: stated here without proof.

> Hopf and Pannwitz [HoPa34] proved that the largest distance between points of $A$ can occur at
> most $n$ times.

```lean
theorem erdos_132.variants.hopf_pannwitz (P : Finset ℝ²) (hP : P.Nonempty) :
    distanceMultiplicity P (Metric.diam (P : Set ℝ²)) ≤ P.card
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L86).

## `Erdos132.erdos_132.variants.second_distance`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000044&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000044&version=1).

> By [HoPa34] the diameter always occurs at least once but at most $n$ times, so
> `erdos_132.parts.i` is equivalent to asking whether a *second* such distance must occur:
> besides the diameter, some other distance occurring at least once but between at most $n$
> pairs of points.

```lean
theorem erdos_132.variants.second_distance : ∀ P : Finset ℝ², 5 ≤ P.card →
    ∃ d ∈ lowMultiplicityDistances P, d ≠ Metric.diam (P : Set ℝ²)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L97).

## `Erdos132.erdos_132.variants.four_points`

Proved here.

> The claim of `erdos_132.parts.i` is false for $n = 4$, as witnessed by two equilateral
> triangles of the same side-length glued together: the common side-length occurs $5 > 4$ times
> and the long diagonal is the only distance of multiplicity at most $4$.

```lean
theorem erdos_132.variants.four_points :
    ∃ P : Finset ℝ², P.card = 4 ∧ (lowMultiplicityDistances P).ncard < 2
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L107).

## `Erdos132.erdos_132.variants.erdos_fishburn`

Solved: stated here without proof.

> Erdős and Fishburn [ErFi95] proved that there are at least two distances occurring at least
> once but between at most $n$ pairs of points, for $n = 5$ and $n = 6$.

```lean
theorem erdos_132.variants.erdos_fishburn (P : Finset ℝ²)
    (hP : P.card = 5 ∨ P.card = 6) :
    2 ≤ (lowMultiplicityDistances P).ncard
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L162).

## `Erdos132.erdos_132.variants.convex_position`

Solved: stated here without proof.

> Clemen, Dumitrescu, and Liu [CDL25] have proved that there are always at least two such distances if $A$ is in convex position (that is, no point lies inside the convex hull of the others). They also prove it is true if the set $A$ is 'not too convex', in a specific technical sense.
>
> [CDL25, Theorem 1.2] states this for all point sets in convex position with $n \geq 5$; the
> hypothesis $n \geq 5$ is necessary, as the four-point configuration of
> `erdos_132.variants.four_points` is in convex position.

```lean
theorem erdos_132.variants.convex_position (P : Finset ℝ²) (hcard : 5 ≤ P.card)
    (hconv : ConvexIndep (P : Set ℝ²)) :
    2 ≤ (lowMultiplicityDistances P).ncard
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 175](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L175).

## `Erdos132.erdos_132.variants.polynomial_count`

Open: stated without proof.

> It may be true that there are at least $n^{1-o(1)}$ many such distances. In [Er97e] Erdős offers \$100 for 'any nontrivial result'.

```lean
theorem erdos_132.variants.polynomial_count :
    ∃ E : ℕ → ℝ, E =o[atTop] (fun _ => (1 : ℝ)) ∧
      ∀ᶠ n : ℕ in atTop, (n : ℝ) ^ (1 - E n) ≤ (minLowMultiplicityDistances n : ℝ)
```

Category `research open`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/132.lean, line 184](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean#L184).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/132.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/132.lean)
- [erdosproblems.com/132](https://www.erdosproblems.com/132)
