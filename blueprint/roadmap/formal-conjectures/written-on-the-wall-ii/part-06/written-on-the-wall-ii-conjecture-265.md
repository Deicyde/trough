---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture265.conjecture265
statement: formalized
---

# Written on the Wall II - Conjecture 265

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture265.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture265.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture265.conjecture265`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053).

> WOWII [Conjecture 265](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ with $\delta(G) \le 3$,
>
> $$\gamma_t(G) \ge \left\lfloor 2\, \mathrm{dist}_{\mathrm{avg}}(B, V) \right\rfloor,$$
>
> where $\gamma_t(G)$ is the total domination number, $\delta(G)$ is the minimum degree, $B$ is the
> periphery (the vertices of maximum eccentricity), and $\mathrm{dist}_{\mathrm{avg}}(B, V)$ is the
> average of the positive distances $\mathrm{dist}(b, v)$ with $b \in B$ and $v \in V$.
>
> The claim is false already for the path $P_3$: $\gamma_t(P_3) = 2$, while $B$ is the two end
> vertices, $\mathrm{dist}_{\mathrm{avg}}(B, V) = 3/2$, and the right side is $3$.

```lean
theorem conjecture265 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 ≤ Fintype.card α → G.minDegree ≤ 3 →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let P := (B ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      ⌊2 * (∑ p ∈ P, (G.dist p.1 p.2 : ℝ)) / P.card⌋ ≤
        (G.totalDominationNumber : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture265.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture265.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture265.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture265.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
