---
declaration: theorem
origin: cited
lean: Erdos320.erdos_320, Erdos320.erdos_320.variants.lower
statement: formalized
---

# Erdős Problem 320

> *References:*
> - [erdosproblems.com/320](https://www.erdosproblems.com/320)
> - [BGMS25] Bettin, S., Grenié, L., Molteni, G. and Sanna, C., *A lower bound for the number of
>   Egyptian fractions*. arXiv:2509.10030 (2025).
> - [BlEr75] Bleicher, M. N. and Erdős, P., *The number of distinct subsums of
>   $\sum_{1}^{N} 1/i$*. Math. Comp. (1975), 29-42.
> - [BlEr76b] Bleicher, M. N. and Erdős, P., *Denominators of Egyptian fractions. II*. Illinois J.
>   Math. (1976), 598-613.
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980).
> - [Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000035)

*Quoted from [FormalConjectures/ErdosProblems/320.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/320.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/320](https://www.erdosproblems.com/320).

The file states 2 research or textbook statements: 2 solved.

## `Erdos320.erdos_320`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000035](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000035).

> Let $S(N)$ count the number of distinct sums of the form $\sum_{n\in A}\frac{1}{n}$ for
> $A\subseteq \{1,\ldots,N\}$. Estimate $S(N)$.
>
> The order of magnitude of $\log S(N)$ is known:
>
> $$\log S(N) \asymp \frac{N}{\log N}\prod_{j=3}^{k}\log_j N,$$
>
> where $k$ is chosen such that $\log_k N = O(1)$. The lower bound is due to Bettin, Grenié,
> Molteni, and Sanna [BGMS25]. The upper bound was proved by GPT 5.6 Sol (prompted by Young, Zhu,
> and Luo), using the iterative upper bound of Bleicher and Erdős [BlEr76b] (as reported on
> erdosproblems.com).

```lean
theorem erdos_320 :
    (fun N : ℕ ↦ log (S N)) =Θ[atTop] erdos_320.answer
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/320.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/320.lean#L82).

## `Erdos320.erdos_320.variants.lower`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000035](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000035).

> Bettin, Grenié, Molteni, and Sanna [BGMS25] proved the lower bound
>
> $$\log S(N) \geq \frac{N}{\log N}\left(2\log 2\left(1-\frac{3/2}{\log_kN}\right)
> \prod_{i=3}^k\log_iN\right),$$
>
> valid for $k\geq 4$ and $\log_kN\geq 3/2$ (as reported on erdosproblems.com).
>
> Since `Real.log` is defined on all of $\mathbb{R}$, the condition $\log_k N \geq 3/2$ is
> formalised as $\log_i N \geq 3/2$ for all $i \leq k$. This is equivalent to it for the genuine
> iterated logarithm and ensures that every intermediate iterate is positive.

```lean
theorem erdos_320.variants.lower (N k : ℕ) (hk : 4 ≤ k) (hkN : ∀ i ≤ k, 3 / 2 ≤ log^[i] N) :
    N / log N * (2 * log 2 * (1 - 3 / 2 / log^[k] N) * ∏ i ∈ Finset.Icc 3 k, log^[i] N) ≤
      log (S N)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/320.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/320.lean#L98).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/320.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/320.lean)
- [erdosproblems.com/320](https://www.erdosproblems.com/320)
