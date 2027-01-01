---
declaration: theorem
origin: cited
lean: Arxiv.«2409.04042».ramsey_turan_k3_k6_upper_bound
statement: formalized
---

# A step towards the Ramsey–Turán conjecture for $K_3$ and $K_6$

> A graph $G$ is $(K_p, K_q)$-free if its edges can be coloured red and blue so that there is no red
> $K_p$ and no blue $K_q$. Let $\mathrm{RT}(n, p, q, \delta n)$ be the maximum number of edges of an
> $n$-vertex $(K_p, K_q)$-free graph with independence number at most $\delta n$, and let
> $\rho(p, q, \delta)$ be the limit of $\mathrm{RT}(n, p, q, \delta n) / n^2$. Kim, Kim and Liu (2019)
> showed $\rho(3, 6, \delta) \ge 5/12 + \delta/2 + 2 \delta^2$ by an explicit construction and
> conjectured equality for all sufficiently small $\delta > 0$. Hu and Lin prove the upper bound
> $\rho(3, 6, \delta) \le 5/12 + \delta/2 + 2.1025 \delta^2$.
>
> *Reference:* [arxiv/2409.04042](https://arxiv.org/abs/2409.04042)
> **A step towards the Ramsey-Turán conjecture for $K_3$ and $K_6$**
> by *Xinyu Hu, Qizhong Lin*

*Quoted from [FormalConjectures/Arxiv/2409.04042/RamseyTuranK3K6.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2409.04042/RamseyTuranK3K6.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2409.04042».ramsey_turan_k3_k6_upper_bound`

Open: stated without proof.

> Conjecture of Kim, Kim and Liu: there is $\delta_0 > 0$ such that for every
> $0 < \delta < \delta_0$ the Ramsey–Turán density satisfies
> $\rho(3, 6, \delta) \le 5/12 + \delta/2 + 2 \delta^2$. That is, for every $\varepsilon > 0$ and all
> large $n$, every $n$-vertex graph with independence number at most $\delta n$ whose edges can be
> coloured with no red $K_3$ and no blue $K_6$ has at most
> $(5/12 + \delta/2 + 2 \delta^2 + \varepsilon) n^2$ edges. The matching lower bound is the
> construction of Kim, Kim and Liu.

```lean
theorem ramsey_turan_k3_k6_upper_bound :
    ∃ δ₀ : ℝ, 0 < δ₀ ∧ ∀ δ : ℝ, 0 < δ → δ < δ₀ → ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop,
      ∀ G : SimpleGraph (Fin n),
        (∃ R : SimpleGraph (Fin n), R ≤ G ∧ R.CliqueFree 3 ∧ (G \ R).CliqueFree 6) →
        (G.indepNum : ℝ) ≤ δ * n →
        (G.edgeFinset.card : ℝ) ≤ (5 / 12 + δ / 2 + 2 * δ ^ 2 + ε) * n ^ 2
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2409.04042/RamseyTuranK3K6.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2409.04042/RamseyTuranK3K6.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2409.04042/RamseyTuranK3K6.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2409.04042/RamseyTuranK3K6.lean)
- [arxiv/2409.04042](https://arxiv.org/abs/2409.04042)
