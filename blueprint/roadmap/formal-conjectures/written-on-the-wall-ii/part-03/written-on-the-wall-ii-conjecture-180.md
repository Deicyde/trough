---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture180.conjecture180
statement: formalized
---

# Written on the Wall II - Conjecture 180

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture180.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture180.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture180.conjecture180`

Open: stated without proof.

> WOWII [Conjecture 180](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on at least two vertices,
>
> $$L_s(G) + b(G) \ge 1 + \alpha(G) + \max_v \operatorname{dist}_{\mathrm{even}}(v),$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree, $b(G)$ is the order of a
> largest induced bipartite subgraph, $\alpha(G)$ is the independence number and
> $\operatorname{dist}_{\mathrm{even}}(v)$ is the number of vertices at even distance from $v$.

```lean
theorem conjecture180 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    let maxDistEven := (Finset.univ.image (distEven G)).max' (by simp)
    1 + (G.indepNum : ℝ) + maxDistEven ≤ Ls G + b G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture180.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture180.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture180.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture180.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
