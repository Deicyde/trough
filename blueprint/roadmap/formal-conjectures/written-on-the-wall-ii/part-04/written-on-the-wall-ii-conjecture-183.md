---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture183.conjecture183
statement: formalized
---

# Written on the Wall II - Conjecture 183

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a proof submitted on 26
> November 2026 that has not been reviewed. Barlas Ardıç posted a proof in a preprint:
> [doi:10.5281/zenodo.24696228](https://doi.org/10.5281/zenodo.24696228).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture183.conjecture183`

Open: stated without proof.

> WOWII [Conjecture 183](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on at least two vertices,
>
> $$L_s(G) + b(G) \ge \Delta(G^2) + 2\operatorname{rad}(G^2),$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree, $b(G)$ is the order of a
> largest induced bipartite subgraph, and $G^2$ is the square of $G$: two vertices are adjacent
> in $G^2$ when their distance in $G$ is $1$ or $2$.

```lean
theorem conjecture183 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    ((graphSquare G).maxDegree : ℝ) + 2 * (graphSquare G).radius.toNat ≤ Ls G + b G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
