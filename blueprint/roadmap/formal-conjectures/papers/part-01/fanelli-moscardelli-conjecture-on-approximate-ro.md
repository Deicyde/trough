---
declaration: theorem
origin: cited
lean: FanelliMoscardelli.stability_threshold_tight, FanelliMoscardelli.stability_threshold_exact_ge_13
statement: formalized
---

# Fanelli–Moscardelli conjecture on approximate roommates stability

> *Reference:* A. Fanelli and L. Moscardelli,
> [Approximately Stable Matching](https://doi.org/10.3233/FAIA251234), Section 5.
>
> For complete strict preferences on $N$ agents, let $K(N)$ be the least positive rank-improvement
> threshold that guarantees a stable matching for every profile. A pair blocks at threshold $k$
> when both agents gain at least $k$ positions. Singles have rank $N$.

*Quoted from [FormalConjectures/Paper/ApproximatelyStableMatching.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/ApproximatelyStableMatching.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved.

## `FanelliMoscardelli.stability_threshold_tight`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000064&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000064&version=1).

> The universal rank-improvement threshold is $K(N)=\lceil N/2\rceil$ for every sufficiently
> large number of agents.
>
> This conjecture is false: for every integer $N \ge 13$ (both even and odd),
> every complete strict preference profile on $N$ agents admits a $(\lceil N/2\rceil - 1)$-stable
> matching, so $K(N) = \lceil N/2\rceil - 1 < \lceil N/2\rceil$.
> Independently, for every integer $m \ge 3$, every complete strict preference profile on
> $N = 2m + 1$ agents admits an $m$-stable matching, so
> $K(2m + 1) \le m < m + 1 = \lceil (2m + 1) / 2 \rceil$.

```lean
theorem stability_threshold_tight :
    ¬ (∃ N₀ : ℕ, 3 ≤ N₀ ∧
      ∀ N ≥ N₀, Roommates.stabilityThreshold N = (N + 1) / 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L51).

## `FanelliMoscardelli.stability_threshold_exact_ge_13`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1).

> For every integer $N \ge 13$ (both even $N = 2m \ge 14$ and odd $N = 2m - 1 \ge 13$),
> the exact universal rank-improvement stability threshold is $K(N) = \lceil N / 2 \rceil - 1$.

```lean
theorem stability_threshold_exact_ge_13 :
    ∀ N : ℕ, 13 ≤ N → Roommates.stabilityThreshold N = (N + 1) / 2 - 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/ApproximatelyStableMatching.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/ApproximatelyStableMatching.lean)
- [Approximately Stable Matching](https://doi.org/10.3233/FAIA251234)
