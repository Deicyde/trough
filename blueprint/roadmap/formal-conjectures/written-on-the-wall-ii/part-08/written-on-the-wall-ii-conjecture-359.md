---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture359.conjecture359
statement: formalized
---

# Written on the Wall II - Conjecture 359

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture359.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture359.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture359.conjecture359`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 359](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge \frac{1}{2} \mathrm{ecc}(C) + c(\langle S \cup L \rangle),$$
>
> where $\gamma_t(T)$ is the total domination number, $C$ is the center, $\mathrm{ecc}(C)$ is the
> largest distance from a vertex outside $C$ to $C$, $S$ is the set of support vertices (the vertices
> adjacent to a leaf), $L$ is the set of leaves, and $c(\langle S \cup L \rangle)$ is the number of
> components of the subgraph induced by $S \cup L$.
>
> The claim is false. Take the path $x_1 \dots x_{15}$ and add a leaf at each of $x_4$, $x_7$, $x_9$
> and $x_{12}$ ($19$ vertices). Here $\gamma_t = 9$, the center is $\{x_8\}$, and
> $\mathrm{ecc}(C) = 7$.
> The support vertices $x_2, x_4, x_7, x_9, x_{12}, x_{14}$ are pairwise non-adjacent, so
> $\langle S \cup L \rangle$ has $6$ components and the right side is $7/2 + 6 = 19/2$.

```lean
theorem conjecture359 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.IsTree → 2 < Fintype.card α →
      let C := Finset.univ.filter fun v => v ∈ G.center
      let eccC := (Finset.univ.filter fun v => v ∉ C).sup fun v =>
        sInf {d | ∃ x ∈ C, G.dist x v = d}
      let SL := Finset.univ.filter fun v => (∃ u, G.Adj v u ∧ G.degree u = 1) ∨ G.degree v = 1
      (eccC : ℝ) / 2 + Nat.card (G.induce (SL : Set α)).ConnectedComponent ≤
        G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture359.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture359.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture359.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture359.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
