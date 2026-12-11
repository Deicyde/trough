---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture162.conjecture162
statement: formalized
---

# Written on the Wall II - Conjecture 162

> Conjecture 162 (announced Aug. 8, 2005) states that every simple connected graph `G` satisfies
> `Ls(G) ≥ (freq of minimum of λ(v)) * FLOOR[1/δ(G)]`. Here `Ls(G)` is the maximum number of
> leaves of a spanning tree, `λ(v)` is the independence number of the subgraph induced by the
> neighbourhood of `v`, and `δ(G)` is the minimum degree.
>
> The conjecture is true [Hu26]. A connected graph that is not complete has a spanning tree in
> which every simplicial vertex is a leaf. When `δ(G) = 1`, the vertices of minimum local
> independence are exactly the simplicial vertices. When `δ(G) ≥ 2`, the right-hand side is `0`.
>
> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
> - [Hu26] D. Huang, [Simplicial leaves and Graffiti.pc Conjecture 162](https://github.com/p-form/wowii162-lean/blob/b0abb4055b3c8d0a2e3419f9957b92810e105ff6/wowii162.pdf), 2026.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture162.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture162.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture162.conjecture162`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000023&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000023&version=1).

> WOWII [Conjecture 162](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
>
> If `G` is a simple connected graph, then
> `Ls(G) ≥ (freq of minimum of λ(v)) * FLOOR[1/δ(G)]`.
> Here `Ls(G)` is the maximum number of leaves of a spanning tree, `λ(v)` is the
> independence number of the subgraph induced by the neighbourhood of `v`, and `δ(G)` is the
> minimum degree.
>
> The factor `⌊1/δ(G)⌋` is `1` when `δ(G) = 1` and `0` otherwise. Proved in [Hu26]; the linked
> Lean file proves this statement with the definitions of `Ls` and `indepNeighborsCard` used here.

```lean
theorem conjecture162 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    (freqMinIndepNeighbors G : ℝ) * ⌊1 / (G.minDegree : ℝ)⌋ ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture162.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture162.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture162.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture162.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
