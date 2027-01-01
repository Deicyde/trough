---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture82.conjecture82
statement: formalized
---

# Written on the Wall II - Conjecture 82

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture82.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture82.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture82.conjecture82`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 82](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge 2 \left\lceil \tfrac{1}{3} \bigl(2 \, \mathrm{ecc}(B) + 1\bigr) \right\rceil,$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $B$ is the periphery (the vertices of
> maximum eccentricity), and $\mathrm{ecc}(B)$ is the largest distance from a vertex outside $B$ to $B$.
> The statement assumes at least two vertices, because it fails trivially for $K_1$.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}6$, $0\text{-}7$,
> $0\text{-}10$, $1\text{-}6$, $1\text{-}8$, $2\text{-}7$, $3\text{-}8$, $4\text{-}9$, $4\text{-}10$, $5\text{-}9$,
> $6\text{-}10$. Here $\mathrm{tree} = 8$, $B = \{3, 5\}$ and $\mathrm{ecc}(B) = 6$, so the right side is
> $2 \lceil 13/3 \rceil = 10$.

```lean
theorem conjecture82 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let eccB := (Finset.univ.filter fun v => v ∉ B).sup fun v =>
        sInf {d | ∃ x ∈ B, G.dist x v = d}
      2 * ⌈((2 * eccB + 1 : ℕ) : ℝ) / 3⌉ ≤ (G.largestInducedTreeSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture82.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture82.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture82.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture82.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
