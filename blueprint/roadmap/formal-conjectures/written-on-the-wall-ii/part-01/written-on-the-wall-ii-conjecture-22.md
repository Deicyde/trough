---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture22.conjecture22
statement: formalized
---

# Written on the Wall II - Conjecture 22

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture22.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture22.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture22.conjecture22`

Solved: stated here without proof.

> WOWII [Conjecture 22](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\left\lceil 2 \, \mathrm{dist}_{\mathrm{avg}}(B, V) \right\rceil \ge
> \left\lceil 2 \, \mathrm{dist}_{\mathrm{avg}}(V) \right\rceil,$$
>
> where $B$ is the periphery (the vertices of largest eccentricity) and
> $\mathrm{dist}_{\mathrm{avg}}(B, V)$ is the average of the positive distances $d(b, v)$ over ordered
> pairs with $b \in B$, and $\mathrm{dist}_{\mathrm{avg}}(V)$ is the average distance between two
> distinct vertices. The register writes the first term as $\mathrm{dist}(B, V)$ and links it to the
> definition of $\mathrm{dist}_{\mathrm{avg}}(B, V)$.
>
> The claim is false. Take the vertices $0, \dots, 41$. The vertices $2, \dots, 6$ form a clique, $0$
> is adjacent to $2, \dots, 6$, and $1$ is adjacent to $7, \dots, 11$. For $0 \le j \le 29$ and
> $i = j \bmod 5$, the vertex $12 + j$ is adjacent to $2 + i$ and $7 + i$. Here $B = \{0, 1\}$,
> $\mathrm{dist}_{\mathrm{avg}}(B, V) = 84/41$ and $\mathrm{dist}_{\mathrm{avg}}(V) = 718/287$, so the
> left side is $5$ and the right side is $6$. If the pair $\{0, 1\}$ counts once, the average from $B$
> is $164/81$ and the left side is still $5$.

```lean
theorem conjecture22 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let PB := (B ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      let avgB := (∑ p ∈ PB, (G.dist p.1 p.2 : ℝ)) / PB.card
      ⌈2 * G.averageDistance⌉ ≤ ⌈2 * avgB⌉
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture22.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture22.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture22.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture22.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
