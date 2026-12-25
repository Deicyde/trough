---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture184.conjecture184
statement: formalized
---

# Written on the Wall II - Conjecture 184

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a refutation submitted on
> 30 November 2026 that has not been reviewed. Mattia Calzavara refuted it in a preprint:
> [doi:10.5281/zenodo.24659187](https://doi.org/10.5281/zenodo.24659187).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture184.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture184.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture184.conjecture184`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000147&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000147&version=1).

> WOWII [Conjecture 184](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on at least two vertices,
>
> $$L_s(G) + b(G) \ge \Delta(G^2) + 2 \, \mathrm{dist}_{\mathrm{avg}}(B(G^2), V(G^2)),$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree, $b(G)$ is the order of a
> largest induced bipartite subgraph, $G^2$ is the square of $G$, $B(G^2)$ is the set of vertices
> of maximum eccentricity in $G^2$, and $\mathrm{dist}_{\mathrm{avg}}(B, V)$ is the average of the
> distances in $G^2$ from a vertex of $B$ to the other vertices.
>
> The claim is false: Mattia Calzavara gave counterexamples. The smallest one in the preprint's
> one-bridge family has 17 vertices, with $L_s + b = 19$ and right side $19 + 1/64$. The preprint
> does not determine the smallest counterexample overall.

```lean
theorem conjecture184 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 1 < Fintype.card α →
      let H := graphSquare G
      let B := Finset.univ.filter fun v => v ∈ H.maxEccentricityVertices
      (H.maxDegree : ℝ) +
          2 * ((∑ u ∈ B, ∑ v, (H.dist u v : ℝ)) / (B.card * (Fintype.card α - 1))) ≤
        Ls G + b G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture184.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture184.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture184.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture184.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
