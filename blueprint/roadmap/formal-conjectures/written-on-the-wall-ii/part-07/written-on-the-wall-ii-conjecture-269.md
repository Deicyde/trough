---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture269.conjecture269
statement: formalized
---

# Written on the Wall II - Conjecture 269

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a counterexample
> submitted on 27 November 2026 that has not been reviewed. Qirui Zhu and Jiayuan Wang refuted it in
> a preprint: [doi:10.5281/zenodo.24724578](https://doi.org/10.5281/zenodo.24724578).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture269.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture269.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture269.conjecture269`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057).

> WOWII [Conjecture 269](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected $C_4$-free graph $G$ on at least two vertices,
>
> $$\gamma_t(G) \ge \left\lceil 1 + \operatorname{dist}_{\mathrm{avg}}(C) \right\rceil,$$
>
> where $\gamma_t(G)$ is the total domination number, $C$ is the center (the vertices of minimum
> eccentricity), and $\operatorname{dist}_{\mathrm{avg}}(C)$ is the average distance between two
> distinct vertices of $C$ ($0$ when $C$ has one vertex). The graph contains no $4$-cycle, induced
> or not.
>
> The claim is false: Qirui Zhu and Jiayuan Wang gave infinite families of counterexamples. The
> smallest has 170 vertices: hubs $a_1, b_1, a_2, b_2$ with edges $a_1 b_1$ and $a_2 b_2$; for
> $1 \le i \le 21$, a path $a_1 p_i q_i a_2$ with $x_i$ adjacent to $a_1, p_i$ and $z_i$ adjacent to
> $a_2, q_i$; for $1 \le j \le 40$, a path $b_1 u_j v_j b_2$; and one leaf at each of $a_1$ and
> $a_2$. The hubs totally dominate, so $\gamma_t \le 4$, while the average distance in the center
> is $3 + 2/13695$, so the right side is $5$.

```lean
theorem conjecture269 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α] (G : SimpleGraph α),
      G.Connected →
      (¬ ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
        G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a) →
      ⌈1 + distAvgSet G G.center⌉ ≤ (G.totalDominationNumber : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture269.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture269.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture269.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture269.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
