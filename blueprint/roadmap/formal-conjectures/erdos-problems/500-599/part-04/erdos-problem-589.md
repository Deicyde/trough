---
declaration: theorem
origin: cited
lean: Erdos589.erdos_589, Erdos589.erdos_589.variants.furedi_lower_bound, Erdos589.erdos_589.variants.sublinear, Erdos589.erdos_589.variants.balogh_solymosi
statement: formalized
---

# Erdős Problem 589

> *References:*
> - [erdosproblems.com/589](https://www.erdosproblems.com/589)
> - [Fu91b] Füredi, Zoltán, *Maximal independent subsets in Steiner systems and in planar
>   sets*. SIAM J. Discrete Math. (1991), 196–199.
> - [BaSo18] Balogh, József and Solymosi, József, *On the number of points in general
>   position in the plane*. Discrete Anal. (2018), Paper No. 16, 20.

*Quoted from [FormalConjectures/ErdosProblems/589.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/589.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/589](https://www.erdosproblems.com/589).

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 2 API statements, counted here but not shown.

## `Erdos589.erdos_589`

Open: stated without proof.

> Let $g(n)$ be maximal such that in any set of $n$ points in $\mathbb{R}^2$ with no four
> points on a line there exists a subset on $g(n)$ points with no three points on a line.
> Estimate $g(n)$.

```lean
theorem erdos_589 :
    (fun n => (g n : ℝ)) =Θ[atTop] erdos_589.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/589.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/589.lean#L62).

## `Erdos589.erdos_589.variants.furedi_lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000069](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000069).

> Füredi [Fu91b] proved $\sqrt{n\log n}\ll g(n)$.

```lean
theorem erdos_589.variants.furedi_lower_bound :
    (fun n : ℕ => Real.sqrt ((n : ℝ) * Real.log n)) =O[atTop]
      (fun n => (g n : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/589.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/589.lean#L69).

## `Erdos589.erdos_589.variants.sublinear`

Solved: stated here without proof.

> Erdős thought that $g(n)\gg n$, but in fact $g(n)=o(n)$.
> Füredi [Fu91b] proved this using the density Hales–Jewett theorem.

```lean
theorem erdos_589.variants.sublinear :
    (fun n => (g n : ℝ)) =o[atTop] (fun n : ℕ => (n : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/589.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/589.lean#L77).

## `Erdos589.erdos_589.variants.balogh_solymosi`

Solved: stated here without proof.

> Balogh and Solymosi [BaSo18] improved the upper bound to
> $g(n)\ll n^{5/6+o(1)}$. Equivalently, for every $\varepsilon>0$,
> $g(n)\ll n^{5/6+\varepsilon}$.

```lean
theorem erdos_589.variants.balogh_solymosi :
    ∀ ε : ℝ, 0 < ε → (fun n => (g n : ℝ)) =O[atTop]
      (fun n : ℕ => (n : ℝ) ^ (5 / 6 + ε : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/589.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/589.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/589.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/589.lean)
- [erdosproblems.com/589](https://www.erdosproblems.com/589)
