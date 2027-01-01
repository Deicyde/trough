---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture157.conjecture157
statement: formalized
---

# Written on the Wall II - Conjecture 157

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open. A proof was submitted on
> 25 November 2026 and has not been reviewed.
>
> Proved unconditionally by Isabella Yin, Amelia Geng, and Youming Liu
> ([10.5281/zenodo.25465416](https://doi.org/10.5281/zenodo.25465416)): complete 0-`sorry` Lean 4
> formalization using only standard axioms `[propext, Classical.choice, Quot.sound]` and verified
> against this statement via `lake comparator` across Lean's default kernel, `nanoda`, and `con-ron`.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture157.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture157.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture157.conjecture157`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000163&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000163&version=1); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000189&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000189&version=1).

> WOWII [Conjecture 157](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$,
>
> $$L_s(G) \ge f_1(G) + \sqrt{2 \max \{ |E(R(v))| : v \text{ a center of } G \}},$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree, $f_1(G)$ is the number of
> vertices of degree one, $R(v)$ is the set of vertices at distance $\operatorname{rad}(G)$ from
> $v$, and $E(R(v))$ is the set of edges with both ends in $R(v)$.
>
> Proved unconditionally by Isabella Yin, Amelia Geng, and Youming Liu via a BFS shortest-path
> spanning tree $T$ rooted at a center $v_0$ maximizing $|E(R(v_0))|$: all pendant vertices $P$ and
> all non-isolated vertices $U \subseteq R(v_0)$ are disjoint leaves of $T$, and
> $2|E(R(v_0))| \le |U|^2$.

```lean
theorem conjecture157 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    let R (v : α) := Finset.univ.filter fun w => (G.dist v w : ℕ∞) = G.radius
    let maxE := (Finset.univ.filter fun v => G.eccent v = G.radius).sup
      fun v => (internalEdges G (R v)).card
    ((pendantVertices G).card : ℝ) + Real.sqrt (2 * maxE) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture157.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture157.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture157.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture157.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
