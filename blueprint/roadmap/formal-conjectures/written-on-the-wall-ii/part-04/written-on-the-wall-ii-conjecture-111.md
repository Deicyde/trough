---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture111.conjecture111
statement: formalized
---

# Written on the Wall II - Conjecture 111

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open. A proof was submitted on
> 2 December 2026 and has not been reviewed. It has since been formalized unconditionally in Lean 4
> via the linked Palomar entry.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture111.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture111.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture111.conjecture111`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000189&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000189&version=1).

> WOWII [Conjecture 111](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$,
>
> $$\alpha(G) \le \left\lceil 1 + |\overline{N}(S)| \cdot (l_{\mathrm{avg}}(G) - 1) \right\rceil,$$
>
> where $\alpha(G)$ is the independence number, $S$ is the set of vertices of maximum degree
> in the complement $\overline{G}$, $\overline{N}(S)$ is the set of vertices adjacent in
> $\overline{G}$ to a vertex of $S$, and $l_{\mathrm{avg}}(G)$ is the average over $v$ of the
> independence number of the subgraph of $G$ induced by the neighbourhood of $v$.
>
> Proved in Lean 4 in
> [Waleed's Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000189&version=1).

```lean
theorem conjecture111 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    let S := Finset.univ.filter fun v => Gᶜ.degree v = Gᶜ.maxDegree
    let NS := Finset.univ.filter fun w => ∃ v ∈ S, Gᶜ.Adj v w
    (G.indepNum : ℤ) ≤ ⌈1 + (NS.card : ℝ) * (l G - 1)⌉
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture111.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture111.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture111.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture111.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
