---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture434e.conjecture434e
statement: formalized
---

# Written on the Wall II - Conjecture 434e

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture434e.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture434e.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture434e.conjecture434e`

Open: stated without proof.

> WOWII [Conjecture 434e](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 3$ vertices,
>
> $$i(G) \le \mathrm{SW}(G^c) - \operatorname{ecc}(C) + 2,$$
>
> where $i(G)$ is the independent domination number (the minimum size of an independent dominating
> set), $G^c$ is the complement of $G$, $\mathrm{SW}(H)$ is the Szekeres–Wilf number (the largest
> minimum degree of a subgraph of $H$), $C$ is the center of $G$, and $\operatorname{ecc}(C)$ is the
> largest distance from a vertex to $C$.

```lean
theorem conjecture434e (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 3 < Fintype.card α) :
    (G.indepDominationNumber : ℤ) ≤ Gᶜ.szekeresWilfNumber - ecc G G.center + 2
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture434e.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture434e.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture434e.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture434e.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
