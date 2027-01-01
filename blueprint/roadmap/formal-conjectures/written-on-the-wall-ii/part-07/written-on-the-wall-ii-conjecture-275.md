---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture275.conjecture275
statement: formalized
---

# Written on the Wall II - Conjecture 275

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture275.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture275.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture275.conjecture275`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053).

> WOWII [Conjecture 275](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ with $\mathrm{girth}(G) \ge 6$,
>
> $$\gamma_t(G) \ge \delta(G^2) - 1,$$
>
> where $\gamma_t(G)$ is the total domination number and $\delta(G^2)$ is the minimum degree of the
> square of $G$. Here $\mathrm{girth}(G)$ is the length of a shortest cycle, and
> `SimpleGraph.girth` is $0$ for an acyclic graph, so trees are excluded.
>
> The claim is false. Let $G$ consist of two vertices $a$ and $b$ joined by four internally disjoint
> paths of length $3$, so $n = 10$ and $\mathrm{girth}(G) = 6$. Then
> $\gamma_t(G) = 4$, while every vertex has at least $6$ vertices within distance $2$, so
> $\delta(G^2) - 1 = 5$.

```lean
theorem conjecture275 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α),
      G.Connected → 6 ≤ G.girth →
      ((graphSquare G).minDegree : ℤ) - 1 ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture275.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture275.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture275.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture275.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
