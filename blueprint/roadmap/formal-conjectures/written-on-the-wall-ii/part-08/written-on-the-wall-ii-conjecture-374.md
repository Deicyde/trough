---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture374.conjecture374
statement: formalized
---

# Written on the Wall II - Conjecture 374

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture374.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture374.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture374.conjecture374`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 374](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge \mathrm{dist}_{\mathrm{avg}}(B) + \mathrm{median}(T),$$
>
> where $\gamma_t(T)$ is the total domination number, $B$ is the periphery (the vertices of maximum
> eccentricity), $\mathrm{dist}_{\mathrm{avg}}(B)$ is the average distance to $B$ over the vertices
> outside $B$, and $\mathrm{median}(T)$ is the median of the degree sequence.
>
> The claim is false. Take the tree on the vertices $0, \dots, 11$ with the edges $01, 12, 03, 34$
> and $0i$ for $5 \le i \le 11$. Here $\gamma_t = 3$, $B = \{2, 4\}$,
> $\mathrm{dist}_{\mathrm{avg}}(B) = 5/2$ and the median degree is $1$, so the right side is $7/2$.
> The tree is still a counterexample if $\mathrm{dist}_{\mathrm{avg}}(B)$ averages over all vertices,
> with distance $0$ on $B$: then the right side is $37/12$.
>
> The linked Lean proof uses the path on $4$ vertices.

```lean
theorem conjecture374 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.IsTree → 2 < Fintype.card α →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let O := Finset.univ.filter fun v => v ∉ B
      let d := degreeSequence G
      let n := Fintype.card α
      let median : ℝ :=
        if Odd n then d.getD (n / 2) 0 else (d.getD (n / 2 - 1) 0 + d.getD (n / 2) 0) / 2
      (∑ v ∈ O, (sInf {d | ∃ x ∈ B, G.dist x v = d} : ℝ)) / O.card + median ≤
        G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture374.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture374.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture374.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture374.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
