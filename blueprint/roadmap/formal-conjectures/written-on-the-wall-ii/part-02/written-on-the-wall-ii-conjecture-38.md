---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture38.conjecture38
statement: formalized
---

# Written on the Wall II - Conjecture 38

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture38.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture38.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture38.conjecture38`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 38](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \left\lceil \tfrac{1}{2} \bigl(\mathrm{res}(G) + b(G)\bigr) \right\rceil,$$
>
> where $f(G)$ is the order of a largest induced forest, $\mathrm{res}(G)$ is the residue, and $b(G)$
> is the order of a largest induced bipartite subgraph.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $05, 06, 07, 08, 09,
> 15, 16, 17, 18, 19, 26, 27, 28, 29, 37, 38, 39, 48, 49$. This graph is bipartite, so $b = 10$.
> Here $f = 6$ and $\mathrm{res} = 3$, so the right side is $\lceil 13/2 \rceil = 7$.

```lean
theorem conjecture38 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      (⌈((G.residue + G.largestInducedBipartiteSubgraphSize : ℕ) : ℝ) / 2⌉ : ℤ) ≤
        G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture38.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture38.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture38.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture38.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
