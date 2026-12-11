---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture418b.conjecture418b
statement: formalized
---

# Written on the Wall II - Conjecture 418b

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture418b.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture418b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture418b.conjecture418b`

Open: stated without proof.

> WOWII [Conjecture 418b](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 3$ vertices,
>
> $$i(G) \le \alpha(G[V - A]) + |E(G[N(A)])| \, p(G),$$
>
> where $i(G)$ is the independent domination number (the minimum size of an independent dominating
> set), $\alpha(H)$ is the independence number of $H$, $A$ is the set of vertices of minimum degree,
> $N(S)$ is the set of vertices adjacent to a vertex of $S$, and $p(G)$ is the path covering number.

```lean
theorem conjecture418b (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 3 < Fintype.card α) :
    let A := Finset.univ.filter fun v => G.degree v = G.minDegree
    let N : Finset α → Finset α := fun S => Finset.univ.filter fun v => ∃ u ∈ S, G.Adj u v
    G.indepDominationNumber ≤
      (G.induce (↑Aᶜ : Set α)).indepNum + (internalEdges G (N A)).card * G.pathCoverNumber
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture418b.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture418b.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture418b.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture418b.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
