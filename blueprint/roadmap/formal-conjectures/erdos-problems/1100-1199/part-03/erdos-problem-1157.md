---
declaration: theorem
origin: cited
lean: Erdos1157.erdos_1157, Erdos1157.erdos_1157.variants.brown_erdos_sos, Erdos1157.erdos_1157.lower_bound
statement: formalized
---

# Erdős Problem 1157

> *References:*
> - [erdosproblems.com/1157](https://www.erdosproblems.com/1157)
> - [BES73] Brown, W. G. and Erdős, P. and S\'os, V. T., Some extremal problems on {$r$}-graphs.
>   (1973), 53--63.

*Quoted from [FormalConjectures/ErdosProblems/1157.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1157.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1157](https://www.erdosproblems.com/1157).

The file states 3 research or textbook statements: 2 open and 1 solved.

## `Erdos1157.erdos_1157`

Open: stated without proof.

> Let $s,k,r\geq 2$. Let $\mathcal{F}$ be the family of all $r$-uniform hypergraphs with $k$ vertices
> and $s$ edges. Determine
>
> $$\mathrm{ex}_r(n,\mathcal{F}).$$

```lean
theorem erdos_1157 :
    ∀ r k s : ℕ, 2 ≤ r → 2 ≤ k → 2 ≤ s → ∀ n : ℕ,
      Hypergraph.configurationExtremalNumber n r k s = erdos_1157.answer n r k s
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1157.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1157.lean#L43).

## `Erdos1157.erdos_1157.variants.brown_erdos_sos`

Open: stated without proof.

> The Brown–Erdős–Sós conjecture. For $r>t\geq 2$ and $s\geq 3$, if
> $k\geq (r-t)s+t+1$ then $\mathrm{ex}_r(n,\mathcal{F})=o(n^t)$.
> Here $r$ is the uniformity and $t$ is the exponent.

```lean
theorem erdos_1157.variants.brown_erdos_sos (r t k s : ℕ) (ht : 2 ≤ t) (hr : t < r)
    (hs : 3 ≤ s) (hk : (r - t) * s + t + 1 ≤ k) :
    (fun n ↦ (Hypergraph.configurationExtremalNumber n r k s : ℝ)) =o[atTop]
      (fun n ↦ (n : ℝ) ^ t)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1157.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1157.lean#L54).

## `Erdos1157.erdos_1157.lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000211](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000211).

> Brown, Erdős and Sós [BES73] proved that for $k>r\geq 2$ and $s>1$,
>
> $$\mathrm{ex}_r(n,\mathcal{F})\gg_{k,s} n^{(rs-k)/(s-1)}.$$

```lean
theorem erdos_1157.lower_bound (r k s : ℕ) (hr : 2 ≤ r) (hk : r < k) (hs : 1 < s) :
    ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      c * (n : ℝ) ^ (((r : ℝ) * s - k) / (s - 1 : ℝ)) ≤
        (Hypergraph.configurationExtremalNumber n r k s : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1157.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1157.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1157.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1157.lean)
- [erdosproblems.com/1157](https://www.erdosproblems.com/1157)
