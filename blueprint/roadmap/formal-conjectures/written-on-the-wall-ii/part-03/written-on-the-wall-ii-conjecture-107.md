---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture107.conjecture107
statement: formalized
---

# Written on the Wall II - Conjecture 107

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture107.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture107.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture107.conjecture107`

Solved: stated here without proof.

> WOWII [Conjecture 107](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\alpha(G) \le \max_v \mathrm{dist}_{\mathrm{even}}(v) \cdot
> \left\lceil \tfrac{1}{2} \, \mathrm{dist}_{\mathrm{avg}}(B, V) \right\rceil,$$
>
> where $\alpha(G)$ is the independence number, $\mathrm{dist}_{\mathrm{even}}(v)$ is the number of
> vertices at even distance from $v$ (including $v$), $B$ is the periphery (the vertices of largest
> eccentricity) and $\mathrm{dist}_{\mathrm{avg}}(B, V)$ is the average of the positive distances
> $d(b, v)$ over ordered pairs with $b \in B$. The statement assumes two vertices, since $K_1$ gives
> $1 \le 0$.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $0\text{-}6$, $1\text{-}6$,
> $2\text{-}7$, $2\text{-}8$, $2\text{-}9$, $3\text{-}7$, $3\text{-}8$, $3\text{-}9$, $4\text{-}7$,
> $4\text{-}8$, $4\text{-}9$, $5\text{-}9$, $6\text{-}7$, $6\text{-}8$ and $6\text{-}9$. Here
> $\alpha = 6$, $\max_v \mathrm{dist}_{\mathrm{even}}(v) = 5$ and
> $\mathrm{dist}_{\mathrm{avg}}(B, V) = 2$, so the right side is $5$.

```lean
theorem conjecture107 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let PB := (B ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      let avgB := (∑ p ∈ PB, (G.dist p.1 p.2 : ℝ)) / PB.card
      (G.indepNum : ℤ) ≤ Finset.univ.sup (fun v => G.distEven v) * ⌈avgB / 2⌉
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture107.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture107.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture107.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture107.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
