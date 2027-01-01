---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture23.conjecture23
statement: formalized
---

# Written on the Wall II - Conjecture 23

> *Reference:*
> [E. DeLaVina, *Written on the Wall II*, Conjecture 23](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture23.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture23.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture23.conjecture23`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000155](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000155).

> For a simple connected graph `G`, `b(G) ≥ ⌊α(G) + dist_avg(M) / 2⌋`, where `b(G)` is
> the size of a largest induced bipartite subgraph, `α(G)` is the independence number,
> `M` is the set of maximum-degree vertices, and `dist_avg(M)` is the average distance
> between distinct vertices of `M` ([definition 26 in the catalog](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/definitions.json)).
>
> The [catalog's counterexample](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/ceconj23.jpg)
> has `b(G) = 19`, `α(G) = 15`, and `dist_avg(M) = 10`, giving a proposed lower bound of $20$.

```lean
theorem conjecture23 :
  ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
    (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected),
    let M : Set α := {v | G.degree v = G.maxDegree}
    ⌊(G.indepNum : ℝ) + distAvgSet G M / 2⌋ ≤ (b G : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture23.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture23.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture23.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture23.lean)
- [E. DeLaVina, *Written on the Wall II*, Conjecture 23](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
