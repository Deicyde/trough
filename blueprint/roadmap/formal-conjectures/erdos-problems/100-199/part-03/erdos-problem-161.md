---
declaration: theorem
origin: cited
lean: Erdos161.erdos_161.parts.i, Erdos161.erdos_161.parts.ii, Erdos161.erdos_161.variants.upper_bound, Erdos161.erdos_161.variants.three, Erdos161.erdos_161.variants.cfs08_lower_bound, Erdos161.erdos_161.variants.four_window, Erdos161.erdos_161.variants.all_t_window, Erdos161.erdos_161.variants.nikiforov_graphs, Erdos161.erdos_161.variants.erdos_1964_diagonal, Erdos161.erdos_161.variants.of_hypergraph_nikiforov
statement: formalized
---

# Erdős Problem 161

> *References:*
> - [erdosproblems.com/161](https://www.erdosproblems.com/161)
> - [CFS11] Conlon, David and Fox, Jacob and Sudakov, Benny, Large almost monochromatic subsets in
>   hypergraphs. Israel J. Math. (2011), 423--432.
> - [Er64] Erdős, Paul, On extremal problems of graphs and generalized graphs. Israel J. Math. 2
>   (1964), 183--190.
> - [Er90b] Erdős, Paul, Problems and results on graphs and hypergraphs: similarities and differences
>   . Mathematics of Ramsey theory (1990), 12-28.
> - [Mu26] Mubayi, Dhruv, *Large blow-ups of uniform hypergraphs* (2026),
>   [arXiv:2611.33108v1](https://arxiv.org/abs/2611.33108v1).
> - [Ni08] Nikiforov, Vladimir, Graphs with many $r$-cliques have large complete $r$-partite
>   subgraphs. Bull. Lond. Math. Soc. 40 (2008), 23--25.
>   [arXiv:math/0703554](https://arxiv.org/abs/math/0703554)
> - [Ren26] Ren, Ronan Youyi, Erdős Problem #161 in Lean 4: Unconditional Threshold Windows and the
>   Hypergraph Nikiforov Reduction (2026),
>   [PALOMAR-2026-12-08-000005](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1),
>   [imperialsailren-netizen/erdos-161-lean](https://github.com/imperialsailren-netizen/erdos-161-lean),
>   doi:10.5281/zenodo.24771800.

*Quoted from [FormalConjectures/ErdosProblems/161.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/161](https://www.erdosproblems.com/161).

The file states 10 research or textbook statements: 1 open and 9 solved. It also has 2 test statements, counted here but not shown.

## `Erdos161.erdos_161.parts.i`

Open: stated without proof.

> Let $\alpha\in[0,1/2)$ and $n,t\geq 1$. Let $F^{(t)}(n,\alpha)$ be the smallest $m$ such that we can
> $2$-colour the edges of the complete $t$-uniform hypergraph on $n$ vertices such that if $X\subseteq
> [n]$ with $\lvert X\rvert \geq m$ then there are at least $\alpha \binom{\lvert X\rvert}{t}$ many
> $t$-subsets of $X$ of each colour. For fixed $n,t$ as we change $\alpha$ from $0$ to $1/2$ does
> $F^{(t)}(n,\alpha)$ increase continuously or are there jumps? Only one jump?
>
> Here growth is compared up to constant factors as $n\to\infty$. At $\alpha=0$,
> each color must occur, following the source's Ramsey convention. For $t \ge 4$, $\alpha = 0$ is
> the only jump by [Mu26, Corollary 3], while the jump at $\alpha = 0$ for triples ($t = 3$) remains
> open.

```lean
theorem erdos_161.parts.i :
    ∀ t : ℕ, 1 ≤ t →
      {p | p.1 ∈ Set.Ico (0 : ℝ) (1 / 2) ∧ p.2 ∈ Set.Ico (0 : ℝ) (1 / 2) ∧
        (fun n ↦ (Hypergraph.balancedColoringThreshold n t p.1 : ℝ)) =Θ[atTop]
          (fun n ↦ (Hypergraph.balancedColoringThreshold n t p.2 : ℝ))} =
        erdos_161.parts.i.answer t
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L64).

## `Erdos161.erdos_161.parts.ii`

Solved: stated here without proof.

> For fixed $t\geq 3$, do all positive densities below $1/2$ give the same asymptotic order?
>
> The answer is yes by [Mu26, Corollary 3] (and equivalently by combining [Mu26, Theorem 1] with
> `erdos_161.variants.of_hypergraph_nikiforov`). Writing $F_{\mathrm{strict}}^{(t)}(n, \alpha)$ for
> Mubayi's strict-inequality threshold (requiring strictly more than $\alpha \binom{\lvert X\rvert}{t}$
> edges of each colour), at each fixed $0 < \alpha < 1/2$ the Lean threshold satisfies
> $F_{\mathrm{strict}}^{(t)}(n, \alpha/2) \le F^{(t)}(n, \alpha) \le F_{\mathrm{strict}}^{(t)}(n, \alpha)$:
> the upper comparison holds since strict exceeds non-strict and forces positivity, while the
> `0 < count` clause in `Hypergraph.balancedColoringThreshold` ensures the lower comparison also
> holds on subsets $X$ with no edges ($\binom{\lvert X\rvert}{t} = 0$). By [Mu26, Corollary 3],
> both bounds have asymptotic order $\Theta_{t,\alpha}((\log n)^{1/(t-1)})$. The jump at $\alpha = 0$
> for triples ($t = 3$) remains open.

```lean
theorem erdos_161.parts.ii :
    ∀ t : ℕ, 3 ≤ t → ∀ α β : ℝ,
    0 < α → α < 1 / 2 → 0 < β → β < 1 / 2 →
    (fun n ↦ (Hypergraph.balancedColoringThreshold n t α : ℝ)) =Θ[atTop]
      (fun n ↦ (Hypergraph.balancedColoringThreshold n t β : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L87).

## `Erdos161.erdos_161.variants.upper_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Probabilistic upper bound via exponential tilting [Er90b, CFS11]: for all $t \ge 2$ and
> $\alpha \in (0, 1/2)$, $F^{(t)}(n, \alpha) \le C_{t,\alpha} (\log n)^{1/(t-1)}$ for all
> sufficiently large $n$. Formalized unconditionally in [Ren26].

```lean
theorem erdos_161.variants.upper_bound :
    ∀ t : ℕ, 2 ≤ t → ∀ α : ℝ, 0 < α → α < 1 / 2 →
      ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in atTop,
        (Hypergraph.balancedColoringThreshold n t α : ℝ) ≤
          C * (Real.log (n : ℝ)) ^ (1 / ((t : ℝ) - 1))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L105).

## `Erdos161.erdos_161.variants.three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Full unconditional resolution for $t = 3$ [CFS11]: for all $\alpha, \beta \in (0, 1/2)$,
> $F^{(3)}(n, \alpha) = \Theta_{n\to\infty}(F^{(3)}(n, \beta))$. Formalized unconditionally in [Ren26].

```lean
theorem erdos_161.variants.three :
    ∀ α β : ℝ, 0 < α → α < 1 / 2 → 0 < β → β < 1 / 2 →
      (fun n ↦ (Hypergraph.balancedColoringThreshold n 3 α : ℝ)) =Θ[atTop]
        (fun n ↦ (Hypergraph.balancedColoringThreshold n 3 β : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 118](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L118).

## `Erdos161.erdos_161.variants.cfs08_lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Conlon–Fox–Sudakov polylogarithmic lower bound: for all $t \ge 2$ and $\alpha \in (0, 1/2)$,
> there exist $\delta, c > 0$ such that $F^{(t)}(n, \alpha) \ge c (\log n)^\delta$ eventually.
> Formalized unconditionally in [Ren26].

```lean
theorem erdos_161.variants.cfs08_lower_bound :
    ∀ t : ℕ, 2 ≤ t → ∀ α : ℝ, 0 < α → α < 1 / 2 →
      ∃ δ c : ℝ, 0 < δ ∧ 0 < c ∧ ∀ᶠ n : ℕ in atTop,
        c * (Real.log (n : ℝ)) ^ δ ≤ (Hypergraph.balancedColoringThreshold n t α : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L131).

## `Erdos161.erdos_161.variants.four_window`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Quantitative single-jump theorem for $t = 4$ on $(343 / 838, 1 / 2)$, proved unconditionally in
> [Ren26] via link-pigeonhole and $4$-point Bernstein duality.

```lean
theorem erdos_161.variants.four_window :
    ∀ α β : ℝ, 343 / 838 < α → α < 1 / 2 → 343 / 838 < β → β < 1 / 2 →
      (fun n ↦ (Hypergraph.balancedColoringThreshold n 4 α : ℝ)) =Θ[atTop]
        (fun n ↦ (Hypergraph.balancedColoringThreshold n 4 β : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 143](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L143).

## `Erdos161.erdos_161.variants.all_t_window`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Universal exact-exponent discrepancy window for all $t \ge 4$ near $1 / 2$: for every $t \ge 4$
> and $\alpha, \beta \in (1/2 - \Delta_{\mathrm{CFS}}(t), 1/2)$,
> $F^{(t)}(n, \alpha) = \Theta_{t,\alpha}((\log n)^{1/(t-1)})$ and
> $F^{(t)}(n, \alpha) = \Theta_{t,\alpha,\beta}(F^{(t)}(n, \beta))$. Formalized unconditionally in [Ren26].

```lean
theorem erdos_161.variants.all_t_window :
    ∀ t : ℕ, 4 ≤ t →
      ∀ α β : ℝ,
        1 / 2 - erdos161UniversalGap t < α → α < 1 / 2 →
        1 / 2 - erdos161UniversalGap t < β → β < 1 / 2 →
        ((fun n ↦ (Hypergraph.balancedColoringThreshold n t α : ℝ)) =Θ[atTop]
          (fun n ↦ (Real.log (n : ℝ)) ^ ((1 : ℝ) / ((t : ℝ) - 1)))) ∧
        ((fun n ↦ (Hypergraph.balancedColoringThreshold n t α : ℝ)) =Θ[atTop]
          (fun n ↦ (Hypergraph.balancedColoringThreshold n t β : ℝ)))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 179](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L179).

## `Erdos161.erdos_161.variants.nikiforov_graphs`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Equal-part corollary of Nikiforov's theorem for $2$-graphs [Ni08]: `HypergraphNikiforovAt 2 d`
> holds unconditionally for every $d \ge 2$, giving equal parts of size $\ge c \log N$ (without the
> additional polynomial-size part of the full published theorem). Formalized in [Ren26].

```lean
theorem erdos_161.variants.nikiforov_graphs :
    ∀ d : ℕ, 2 ≤ d → HypergraphNikiforovAt 2 d
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 225](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L225).

## `Erdos161.erdos_161.variants.erdos_1964_diagonal`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Erdős's diagonal multipartite theorem [Er64]: `HypergraphNikiforovAt t t` holds unconditionally
> for every $t \ge 2$. Formalized in [Ren26].

```lean
theorem erdos_161.variants.erdos_1964_diagonal :
    ∀ t : ℕ, 2 ≤ t → HypergraphNikiforovAt t t
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 235](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L235).

## `Erdos161.erdos_161.variants.of_hypergraph_nikiforov`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000005&version=1).

> Conditional resolution of Erdős Problem #161: assuming `HypergraphNikiforovConjecture`,
> $F^{(t)}(n, \alpha) = \Theta_{n\to\infty}(F^{(t)}(n, \beta))$ holds for all $t \ge 3$ and
> all $\alpha, \beta \in (0, 1/2)$. Formalized in [Ren26].
>
> Mubayi [Mu26, Theorem 1] supplies this `HypergraphNikiforovConjecture` hypothesis: the
> subhypergraph copy count, the $a n^h$ coefficient, the eventual vertex bound $n \ge n_0$, the
> balanced clique blow-up $K_h^{(k)}[t]$, and the logarithmic base factor match
> `HypergraphNikiforovAt`.

```lean
theorem erdos_161.variants.of_hypergraph_nikiforov :
    HypergraphNikiforovConjecture →
      ∀ t : ℕ, 3 ≤ t → ∀ α β : ℝ,
        0 < α → α < 1 / 2 → 0 < β → β < 1 / 2 →
        (fun n ↦ (Hypergraph.balancedColoringThreshold n t α : ℝ)) =Θ[atTop]
          (fun n ↦ (Hypergraph.balancedColoringThreshold n t β : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/161.lean, line 251](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean#L251).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/161.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/161.lean)
- [erdosproblems.com/161](https://www.erdosproblems.com/161)
