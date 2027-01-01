---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture378.conjecture378
statement: formalized
---

# Written on the Wall II - Conjecture 378

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture378.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture378.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture378.conjecture378`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 378](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge c(\langle M \rangle) + \mathrm{dist}_{\mathrm{avg}}(D_2),$$
>
> where $\gamma_t(T)$ is the total domination number, $M$ is the set of vertices of maximum degree,
> $c(\langle M \rangle)$ is the number of components of the subgraph induced by $M$, $D_2$ is the set
> of vertices of degree $2$, and $\mathrm{dist}_{\mathrm{avg}}(D_2)$ is the average distance to $D_2$
> over the vertices outside $D_2$.
>
> Some trees, such as the star on four vertices, have no vertex of degree $2$, and the average
> distance to $D_2$ is then undefined. The statement below takes
> $\mathrm{dist}_{\mathrm{avg}}(D_2) = 0$ in that case. This is a choice made in the formalization. It
> does not affect the refutation, because the tree below has a vertex of degree $2$.
>
> The claim is false. Take a vertex of degree $3$ with two leaves and a path of length $2$ attached
> ($5$ vertices). Here $\gamma_t = 2$, while $c(\langle M \rangle) = 1$ and
> $\mathrm{dist}_{\mathrm{avg}}(D_2) = 3/2$.

```lean
theorem conjecture378 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.IsTree → 2 < Fintype.card α →
      let M := Finset.univ.filter fun v => G.degree v = G.maxDegree
      let D2 := Finset.univ.filter fun v => G.degree v = 2
      let O := Finset.univ.filter fun v => v ∉ D2
      Nat.card (G.induce (M : Set α)).ConnectedComponent +
          (∑ v ∈ O, (sInf {d | ∃ x ∈ D2, G.dist x v = d} : ℝ)) / O.card ≤
        G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture378.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture378.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture378.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture378.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
