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
> The register (checked 9 December 2026) lists this conjecture as open. Yuekun Wang refuted it with a
> counterexample on 12 vertices:
> [doi:10.5281/zenodo.24908227](https://doi.org/10.5281/zenodo.24908227).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture394.conjecture394`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000039&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000039&version=1).

> WOWII [Conjecture 394](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le \mu(G) + |E(G[A_2])| + |M|,$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$), $\mu(H)$ is the matching number of $H$,
> $A_2$ is the set of vertices of degree two, and $M$ is the set of vertices of minimum local
> independence. The local independence $l(v)$ is the independence number of the subgraph induced
> by the neighbourhood of $v$.
>
> The claim is false: Yuekun Wang gave a counterexample on 12 vertices with 15 edges, graph6
> `KL_GGS@@GOs?`. It is triangle-free, so $l(v) = \deg(v)$, and its only vertex of degree one forms
> $M$. Here $\gamma_2 = 7$, $\mu = 5$ and no two vertices of degree two are adjacent, so the right
> side is $6$.

```lean
theorem conjecture394 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let A2 := Finset.univ.filter fun v => G.degree v = 2
      let M := Finset.univ.filter fun v => ∀ w, indepNeighborsCard G v ≤ indepNeighborsCard G w
      (G.kDominationNumber 2 : ℝ) ≤ G.matchingNumber + (internalEdges G A2).card + M.card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture394.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
