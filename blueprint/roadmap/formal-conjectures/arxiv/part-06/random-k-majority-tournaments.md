---
declaration: theorem
origin: cited
lean: Arxiv.«2603.04174».growthExponent_isBigO
statement: formalized
---

# Random $k$-majority tournaments

> Take $2k - 1$ linear orders of $\{1, \dots, n\}$. The $k$-majority tournament has an edge from $u$
> to $v$ if $u$ precedes $v$ in at least $k$ of the orders. Choose the orders uniformly at random. Let
> $X(n, k)$ be the size of the largest transitive subtournament, and let $r_k$ be the infimum of the
> $\alpha$ such that $E[X(n, k)] \le n^\alpha$ for all large $n$. The paper shows $r_k < 1$ for every
> $k \ge 2$ (for $k = 1$ a single order is transitive, so $r_1 = 1$) and conjectures that $r_k$ is at
> most a constant times $1 / k$.
>
> *Reference:* [arxiv/2603.04174](https://arxiv.org/abs/2603.04174)
> **On Ramsey Properties of k-Majority Tournaments**
> by *Asaf Shapira and Raphael Yuster*

*Quoted from [FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Arxiv.«2603.04174».growthExponent_isBigO`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000044&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000044&version=1).

> **Conjecture 1.4 (disproved).** The product $k r_k$ is unbounded over positive integers $k$.
> See [Han Wu's proof](https://github.com/mimaowang/random-majority-tournaments/blob/a60f3119790e12a4952d01145cf551c996bdb3c3/Proof.lean).

```lean
theorem growthExponent_isBigO :
    ¬ (∃ C : ℝ, ∀ k : ℕ, 1 ≤ k → growthExponent k ≤ C / k)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean#L70).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean)
- [arxiv/2603.04174](https://arxiv.org/abs/2603.04174)
