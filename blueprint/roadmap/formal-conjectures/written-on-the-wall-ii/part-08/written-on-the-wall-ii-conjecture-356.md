---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture356.conjecture356
statement: formalized
---

# Written on the Wall II - Conjecture 356

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a proof submitted on 4
> December 2026 that has not been reviewed.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture356.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture356.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture356.conjecture356`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000039](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000039).

> WOWII [Conjecture 356](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \ge |C| \cdot \mathrm{dist}_{\mathrm{avg}}(L),$$
>
> where $\gamma_t(T)$ is the total domination number, $C$ is the center of $T$, $L$ is the set of
> leaves, and $\mathrm{dist}_{\mathrm{avg}}(L)$ is the average of the positive distances
> $\mathrm{dist}(v, L)$ over the vertices $v$ of $T$.

```lean
theorem conjecture356 (T : SimpleGraph α) [DecidableRel T.Adj] (hT : T.IsTree)
    (hn : 2 < Fintype.card α) :
    let L : Set α := {v | T.degree v = 1}
    let P := Finset.univ.filter fun v => 0 < distToSet T v L
    (T.center.ncard : ℝ) * ((∑ v ∈ P, distToSet T v L : ℕ) : ℝ) / P.card ≤
      T.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture356.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture356.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture356.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture356.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
