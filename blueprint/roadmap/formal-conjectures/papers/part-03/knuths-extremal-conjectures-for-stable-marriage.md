---
declaration: theorem
origin: cited
lean: KnuthStableMarriage.minimum_proposals, KnuthStableMarriage.maximum_proposals, KnuthStableMarriage.cyclic_maximizers
statement: formalized
---

# Knuth's extremal conjectures for stable marriage

> *Reference:* D. E. Knuth,
> [An Exact Analysis of Stable Allocation](https://doi.org/10.1006/jagm.1996.0020),
> *Journal of Algorithms* 20 (1996), 431–442, Section 6, p. 441.
> The [preprint](https://arxiv.org/pdf/math/9503235#page=8) has the conjectures in Section 6.
>
> Men have independent uniformly random complete strict rankings. Women's rankings are fixed.
> The expected proposal count equals the expected sum of men's one-based assigned ranks.
>
> [Wu26] Han Wu, *The maximum expected number of proposals in stable marriage*,
> [Palomar](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1).

*Quoted from [FormalConjectures/Paper/KnuthStableMarriage.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KnuthStableMarriage.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements, counted here but not shown.

## `KnuthStableMarriage.minimum_proposals`

Open: stated without proof.

> Knuth asks whether the expected number of proposals is always at least $(n+1)H_n-n$.
> The lower bound is attained when all women have the same ranking of men.

```lean
theorem minimum_proposals (n : ℕ) (hn : 1 ≤ n) (Q : Priorities n) :
    (n + 1 : ℝ) * (harmonic n : ℝ) - n ≤ expectedProposals Q
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/KnuthStableMarriage.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KnuthStableMarriage.lean#L74).

## `KnuthStableMarriage.maximum_proposals`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1).

> Cyclic rankings maximize the expected number of proposals for every $n \ge 1$ [Wu26].

```lean
theorem maximum_proposals (n : ℕ) (hn : 1 ≤ n) (Q : Priorities n) :
    expectedProposals Q ≤ expectedProposals (cyclicPriorities n)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/KnuthStableMarriage.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KnuthStableMarriage.lean#L83).

## `KnuthStableMarriage.cyclic_maximizers`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1).

> For $n \ge 3$, every maximizer is cyclic up to relabeling both sides [Wu26].
> For $n=2$, every priority profile has the same expected proposal count, including noncyclic ones.

```lean
theorem cyclic_maximizers (n : ℕ) (hn : 3 ≤ n) (Q : Priorities n) :
    (∀ R : Priorities n, expectedProposals R ≤ expectedProposals Q) ↔ IsCyclic Q
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/KnuthStableMarriage.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KnuthStableMarriage.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/KnuthStableMarriage.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KnuthStableMarriage.lean)
- [An Exact Analysis of Stable Allocation](https://doi.org/10.1006/jagm.1996.0020)
