---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture182.conjecture182
statement: formalized
---

# Written on the Wall II - Conjecture 182

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a submission that has
> not been reviewed.
>
> As in Conjecture 181, the degrees of the vertices of $B(G^2)$ are measured in $G^2$.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture182.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture182.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture182.conjecture182`

Open: stated without proof.

> WOWII [Conjecture 182](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> For a simple connected graph $G$ on at least two vertices,
>
> $$L_s(G) + b(G) \ge \Delta(B(G^2)) + \mathrm{diam}(G),$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree, $b(G)$ is the order of a
> largest induced bipartite subgraph, $G^2$ is the square of $G$, $B(G^2)$ is the set of vertices
> of maximum eccentricity in $G^2$, and $\Delta(B(G^2))$ is the largest degree in $G^2$ of a vertex
> of $B(G^2)$.

```lean
theorem conjecture182 {α : Type*} [Fintype α] [DecidableEq α] [Nontrivial α]
    (G : SimpleGraph α) [DecidableRel G.Adj] (hG : G.Connected) :
    let H := graphSquare G
    let B := Finset.univ.filter fun v => v ∈ H.maxEccentricityVertices
    ((B.sup fun v => H.degree v : ℕ) : ℝ) + G.diam ≤ Ls G + b G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture182.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture182.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture182.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture182.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
