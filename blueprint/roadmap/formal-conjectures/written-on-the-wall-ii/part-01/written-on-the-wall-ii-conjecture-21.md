---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture21.conjecture21
statement: formalized
---

# Written on the Wall II - Conjecture 21

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture21.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture21.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture21.conjecture21`

Solved: stated here without proof.

> WOWII [Conjecture 21](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$b(G) \ge \left\lceil 2 \, \mathrm{dist}_{\mathrm{avg}}(B, V) \right\rceil,$$
>
> where $b(G)$ is the order of a largest induced bipartite subgraph, $B$ is the periphery (the
> vertices of largest eccentricity) and $\mathrm{dist}_{\mathrm{avg}}(B, V)$ is the average of the
> positive distances $d(b, v)$ over ordered pairs with $b \in B$. The register writes the bound as
> $b(G) \ge b(G) \ge \lceil 2 \, \mathrm{dist}_{\mathrm{avg}}(B, V) \rceil$.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $0\text{-}4$, $0\text{-}7$,
> $0\text{-}9$, $1\text{-}5$, $1\text{-}8$, $2\text{-}6$, $2\text{-}8$, $3\text{-}7$, $4\text{-}7$,
> $4\text{-}9$, $5\text{-}8$, $6\text{-}9$ and $7\text{-}9$. Here $b = 7$, $B = \{1, 3, 5\}$ and
> $\mathrm{dist}_{\mathrm{avg}}(B, V) = 95/27$, so the right side is $8$.

```lean
theorem conjecture21 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let PB := (B ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      let avgB := (∑ p ∈ PB, (G.dist p.1 p.2 : ℝ)) / PB.card
      ⌈2 * avgB⌉ ≤ (G.largestInducedBipartiteSubgraphSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture21.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture21.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture21.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture21.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
