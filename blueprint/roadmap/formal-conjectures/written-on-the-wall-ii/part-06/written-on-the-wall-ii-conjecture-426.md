---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture426.conjecture426
statement: formalized
---

# Written on the Wall II - Conjecture 426

> Conjecture 426 (announced Dec. 8, 2010) states: let `G` be a connected graph on `n > 3` vertices
> and `M` the set of vertices of maximum degree. Then `i(G) ≤ n - γ(G[N(M)])`, where `i(G)` is the
> independent domination number, `γ` the domination number and `N(M)` the set of vertices adjacent
> to at least one vertex of `M`.
>
> The conjecture is true [Hu26], and the bound holds for every vertex set `M`. Let `J` be a maximal
> independent subset of `M` and `I` a maximal independent set of `G` containing `J`. Every vertex of
> `N(M) ∩ I` has a neighbour in `M \ J`, which lies in `N(M) \ I`; so `N(M) \ I` dominates
> `G[N(M)]`, and `γ(G[N(M)]) ≤ n - |I| ≤ n - i(G)`. Stars attain the bound.
>
> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
> - [Hu26] D. Huang, [Independent domination and the neighbourhood of the maximum-degree vertices:
>   Graffiti.pc Conjecture 426](https://github.com/p-form/wowii426-lean/blob/ada10fd054d01b261045217994c9fa040e5c1c17/wowii426.pdf), 2026.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture426.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture426.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture426.conjecture426`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000004&version=1).

> WOWII [Conjecture 426](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
> (announced Dec. 8, 2010): let `G` be a connected graph on `n > 3` vertices and `M` the vertices of
> maximum degree. Then `i(G) ≤ n - γ(G[N(M)])`, where `i` is the independent domination number,
> `γ` the domination number and `N(M)` the set of vertices adjacent to a vertex of `M`.

```lean
theorem conjecture426 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 3 < Fintype.card α) :
    (G.indepDominationNumber : ℤ) ≤ Fintype.card α -
      (G.induce (setNeighborhood G (maxDegreeVertices G) : Set α)).dominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture426.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture426.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture426.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture426.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
