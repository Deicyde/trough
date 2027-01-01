---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture79.conjecture79
statement: formalized
---

# Written on the Wall II - Conjecture 79

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture79.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture79.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture79.conjecture79`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 79](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge (n \bmod 2) \left\lceil 2 \, \mathrm{dist}_{\mathrm{avg}}(G) \right\rceil,$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $n$ is the number of vertices, and
> $\mathrm{dist}_{\mathrm{avg}}(G)$ is the average distance between two distinct vertices.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}4$, $0\text{-}8$,
> $1\text{-}5$, $1\text{-}8$, $1\text{-}9$, $1\text{-}10$, $2\text{-}6$, $2\text{-}9$, $3\text{-}7$, $3\text{-}10$,
> $4\text{-}8$, $6\text{-}9$, $7\text{-}10$, $8\text{-}9$, $8\text{-}10$, $9\text{-}10$. Here $\mathrm{tree} = 4$ and
> $\mathrm{dist}_{\mathrm{avg}} = 112/55$, so the right side is $\lceil 224/55 \rceil = 5$.

```lean
theorem conjecture79 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      ((Fintype.card α % 2 : ℕ) : ℤ) * ⌈2 * G.averageDistance⌉ ≤ G.largestInducedTreeSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture79.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture79.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture79.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture79.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
