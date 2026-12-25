---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture169.conjecture169
statement: formalized
---

# Written on the Wall II - Conjecture 169

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open. A proof was submitted on
> 25 November 2026 and has not been reviewed.
>
> Proved unconditionally by Wen Xia, Yingshi Gu, and Youming Liu
> ([10.5281/zenodo.25434826](https://doi.org/10.5281/zenodo.25434826)): complete 0-`sorry` Lean 4
> formalization using only standard axioms `[propext, Classical.choice, Quot.sound]` and verified
> against this statement via `lake comparator` across Lean's default kernel, `nanoda`, and `con-ron`.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture169.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture169.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture169.conjecture169`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000052&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000052&version=1).

> WOWII [Conjecture 169](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$,
>
> $$L_s(G) \ge 1 + \max_v \operatorname{dist}_{\mathrm{even}}(v) - \min_v \operatorname{dist}_{\mathrm{even}}(v),$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree and
> $\operatorname{dist}_{\mathrm{even}}(v)$ is the number of vertices at even distance from $v$.
>
> The graph has at least two vertices. On $K_1$ the inequality reads $0 \ge 1$.
>
> Proved unconditionally by Wen Xia, Yingshi Gu, and Youming Liu by averaging an odd-layer BFS
> connected dominating set bound ($L_s(G) \ge 1 + 2|E_v| - n$) at a maximizer $v$ with an even-layer
> BFS connected dominating set bound ($L_s(G) \ge 1 + n - 2|E_u|$) at a minimizer $u$.

```lean
theorem conjecture169 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    let maxDistEven := (Finset.univ.image (distEven G)).max' (by simp)
    let minDistEven := (Finset.univ.image (distEven G)).min' (by simp)
    1 + (maxDistEven : ℝ) - minDistEven ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture169.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture169.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture169.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture169.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
