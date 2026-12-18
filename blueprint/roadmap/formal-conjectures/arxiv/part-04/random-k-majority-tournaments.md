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

*Quoted from [FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2603.04174».growthExponent_isBigO`

Open: stated without proof.

> **Conjecture 1.4.** The growth exponent $r_k$ is $O(1 / k)$.

```lean
theorem growthExponent_isBigO :
    ∃ C : ℝ, ∀ k : ℕ, 1 ≤ k → growthExponent k ≤ C / k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.04174/MajorityTournaments.lean)
- [arxiv/2603.04174](https://arxiv.org/abs/2603.04174)
