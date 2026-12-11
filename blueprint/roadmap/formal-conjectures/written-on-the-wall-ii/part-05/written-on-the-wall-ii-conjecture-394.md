---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture394.conjecture394
statement: formalized
---

# Written on the Wall II - Conjecture 394

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open. A record by Yuekun Wang
> describes materials for a manuscript that refutes it with a minimum counterexample:
> [doi:10.5281/zenodo.24908226](https://doi.org/10.5281/zenodo.24908226).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture394.conjecture394`

Open: stated without proof.

> WOWII [Conjecture 394](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le \mu(G) + |E(G[A_2])| + |M|,$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$), $\mu(H)$ is the matching number of $H$,
> $A_2$ is the set of vertices of degree two, and $M$ is the set of vertices of minimum local
> independence. The local independence $l(v)$ is the independence number of the subgraph induced
> by the neighbourhood of $v$.

```lean
theorem conjecture394 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 2 < Fintype.card α) :
    let A2 := Finset.univ.filter fun v => G.degree v = 2
    let M := Finset.univ.filter fun v => ∀ w, indepNeighborsCard G v ≤ indepNeighborsCard G w
    (G.kDominationNumber 2 : ℝ) ≤ G.matchingNumber + (internalEdges G A2).card + M.card
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
