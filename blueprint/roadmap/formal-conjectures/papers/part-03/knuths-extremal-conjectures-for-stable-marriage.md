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

*Quoted from [FormalConjectures/Paper/KnuthStableMarriage.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KnuthStableMarriage.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved. It also has 2 test statements, counted here but not shown.

## `KnuthStableMarriage.minimum_proposals`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000077&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000077&version=1).

> Knuth asks whether the expected number of proposals is always at least $(n+1)H_n-n$.
> The lower bound is attained when all women have the same ranking of men.
>
> [Han Wu's proof](https://github.com/mimaowang/knuth-minimum-proposals) adds a woman who rejects
> every proposal. Her position on each man's list is chosen independently and uniformly at random.
> Let $S$ be the set of men who propose to her. Let $D$ count the men in $S$ whose eventual partners
> receive no other proposals. The original expected proposal count minus Knuth's bound equals
> $(n+1)(\Pr(S \ne \varnothing) - \mathbb{E}[D])$.
>
> The proof groups outcomes by the number of rejections each man receives, including those from
> the extra woman. Within each group, inclusion-exclusion on the rejection graph yields a signed
> count of directed forests. The forest terms regroup into a sum of nonnegative determinants.

```lean
theorem minimum_proposals (n : ℕ) (hn : 1 ≤ n) (Q : Priorities n) :
    (n + 1 : ℝ) * (harmonic n : ℝ) - n ≤ expectedProposals Q
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/KnuthStableMarriage.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KnuthStableMarriage.lean#L85).

## `KnuthStableMarriage.maximum_proposals`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1).

> Cyclic rankings maximize the expected number of proposals for every $n \ge 1$ [Wu26].

```lean
theorem maximum_proposals (n : ℕ) (hn : 1 ≤ n) (Q : Priorities n) :
    expectedProposals Q ≤ expectedProposals (cyclicPriorities n)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/KnuthStableMarriage.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KnuthStableMarriage.lean#L94).

## `KnuthStableMarriage.cyclic_maximizers`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000135&version=1).

> For $n \ge 3$, every maximizer is cyclic up to relabeling both sides [Wu26].
> For $n=2$, every priority profile has the same expected proposal count, including noncyclic ones.

```lean
theorem cyclic_maximizers (n : ℕ) (hn : 3 ≤ n) (Q : Priorities n) :
    (∀ R : Priorities n, expectedProposals R ≤ expectedProposals Q) ↔ IsCyclic Q
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/KnuthStableMarriage.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KnuthStableMarriage.lean#L104).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/KnuthStableMarriage.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KnuthStableMarriage.lean)
- [An Exact Analysis of Stable Allocation](https://doi.org/10.1006/jagm.1996.0020)
