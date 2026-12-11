---
declaration: theorem
origin: cited
lean: FanelliMoscardelli.stability_threshold_tight, FanelliMoscardelli.stability_threshold_exact_ge_13, FanelliMoscardelli.stability_threshold_odd, FanelliMoscardelli.stability_threshold_exact_le_ten, FanelliMoscardelli.stability_threshold_sandwich_of_seven_le
statement: formalized
---

# Fanelli–Moscardelli conjecture on approximate roommates stability

> *References:*
> - [FM25] A. Fanelli and L. Moscardelli,
>   [Approximately Stable Matching](https://doi.org/10.3233/FAIA251234), Section 5.
> - [Ch26] Y. Chen, [Phase Transition and Tight Asymptotic Bounds for Approximate Stable
>   Roommates](https://doi.org/10.5281/zenodo.24593321) (`v2.0.0`, 2026).
>
> For complete strict preferences on $N$ agents, let $K(N)$ be the least positive rank-improvement
> threshold that guarantees a stable matching for every profile. A pair blocks at threshold $k$
> when both agents gain at least $k$ positions. Singles have rank $N$.

*Quoted from [FormalConjectures/Paper/ApproximatelyStableMatching.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 solved.

## `FanelliMoscardelli.stability_threshold_tight`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000064&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000064&version=1); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2).

> The universal rank-improvement threshold is $K(N)=\lceil N/2\rceil$ for every sufficiently
> large number of agents.
>
> This conjecture is false: for every integer $N \ge 13$ (both even and odd),
> every complete strict preference profile on $N$ agents admits a $(\lceil N/2\rceil - 1)$-stable
> matching, so $K(N) = \lceil N/2\rceil - 1 < \lceil N/2\rceil$.
> Independently, for every integer $m \ge 3$, every complete strict preference profile on
> $N = 2m + 1$ agents admits an $m$-stable matching, so
> $K(2m + 1) \le m < m + 1 = \lceil (2m + 1) / 2 \rceil$ [Ch26].

```lean
theorem stability_threshold_tight :
    ¬ (∃ N₀ : ℕ, 3 ≤ N₀ ∧
      ∀ N ≥ N₀, Roommates.stabilityThreshold N = (N + 1) / 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L56).

## `FanelliMoscardelli.stability_threshold_exact_ge_13`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000033&version=1).

> For every integer $N \ge 13$ (both even $N = 2m \ge 14$ and odd $N = 2m - 1 \ge 13$),
> the exact universal rank-improvement stability threshold is $K(N) = \lceil N / 2 \rceil - 1$.

```lean
theorem stability_threshold_exact_ge_13 :
    ∀ N : ℕ, 13 ≤ N → Roommates.stabilityThreshold N = (N + 1) / 2 - 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L67).

## `FanelliMoscardelli.stability_threshold_odd`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2).

> For every $k \ge 3$, the universal stability threshold on $N = 2k + 1$ agents is
> $K(2k + 1) = k$ [Ch26]; in particular this settles $K(7) = 3$, $K(9) = 4$, and $K(11) = 5$
> below the $N \ge 13$ regime.

```lean
theorem stability_threshold_odd {k : ℕ} (hk : 3 ≤ k) :
    Roommates.stabilityThreshold (2 * k + 1) = k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L78).

## `FanelliMoscardelli.stability_threshold_exact_le_ten`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2).

> The exact values of $K(N)$ for $0 \le N \le 10$ (with $K(0) = 1$ vacuously) are
> $1, 1, 1, 2, 2, 3, 3, 3, 3, 4, 4$: equality $K(N) = \lceil N/2 \rceil$ holds for $3 \le N \le 6$
> [FM25], whereas a phase transition occurs at $N = 7$ with $K(7) = K(8) = 3 < 4$ and
> $K(9) = K(10) = 4 < 5$ [Ch26].

```lean
theorem stability_threshold_exact_le_ten :
    Roommates.stabilityThreshold 0 = 1 ∧
      Roommates.stabilityThreshold 1 = 1 ∧
      Roommates.stabilityThreshold 2 = 1 ∧
      Roommates.stabilityThreshold 3 = 2 ∧
      Roommates.stabilityThreshold 4 = 2 ∧
      Roommates.stabilityThreshold 5 = 3 ∧
      Roommates.stabilityThreshold 6 = 3 ∧
      Roommates.stabilityThreshold 7 = 3 ∧
      Roommates.stabilityThreshold 8 = 3 ∧
      Roommates.stabilityThreshold 9 = 4 ∧
      Roommates.stabilityThreshold 10 = 4
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L90).

## `FanelliMoscardelli.stability_threshold_sandwich_of_seven_le`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000018&version=2).

> For every $N \ge 7$, the universal stability threshold satisfies
> $\lfloor (N - 1)/2 \rfloor \le K(N) \le \lceil N/2 \rceil$, improving the $\Omega(\sqrt{N})$
> lower bound of [FM25] to within $1$ of the upper bound [Ch26] (and in particular bounding the
> remaining market size $N = 12$ to $5 \le K(12) \le 6$).

```lean
theorem stability_threshold_sandwich_of_seven_le {N : ℕ} (hN : 7 ≤ N) :
    (N - 1) / 2 ≤ Roommates.stabilityThreshold N ∧
      Roommates.stabilityThreshold N ≤ (N + 1) / 2
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/ApproximatelyStableMatching.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/ApproximatelyStableMatching.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/ApproximatelyStableMatching.lean)
- [Approximately Stable Matching](https://doi.org/10.3233/FAIA251234)
