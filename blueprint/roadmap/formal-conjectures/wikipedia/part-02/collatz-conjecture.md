---
declaration: theorem
origin: cited
lean: CollatzConjecture.collatz_conjecture, CollatzConjecture.collatz_conjecture_of_le_two_pow_71, CollatzConjecture.two_pow_71_lt_iterate, CollatzConjecture.exists_pos_hasLogTimeDensity, CollatzConjecture.hasLogTimeDensity_163, CollatzConjecture.hasLogTimeDensity_116, CollatzConjecture.le_period_collatzShortcut, CollatzConjecture.diophantine_terminal, CollatzConjecture.not_isMCycle_of_le_91_of_barina, CollatzConjecture.not_isMCycle_101, CollatzConjecture.no_nontrivial_collatz_cycles
statement: formalized
---

# Collatz conjecture

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Collatz_conjecture)
> * [erdosproblems.com/1135](https://www.erdosproblems.com/1135)
> * [Gu04] Guy, Richard K., Unsolved problems in number theory. (2004), xviii+437.
> * [La10] Lagarias, Jeffrey C., The {$3x+1$} problem: an overview. (2010), 3--29.
> * [La16] Lagarias, Jeffrey C., Erdős, Klarner, and the {$3x+1$} problem. Amer. Math. Monthly
>   (2016), 753--776.
> * [La85] Lagarias, Jeffrey C., The {$3x+1$} problem and its generalizations. Amer. Math. Monthly
>   (1985), 3--23.
> * [Ba25] Bařina, David, Improved verification limit for the convergence of the Collatz
>   conjecture. J. Supercomput. **81** (2025), 810.
>   [DOI](https://doi.org/10.1007/s11227-025-07337-0)
> * [El93] Eliahou, Shalom, The {$3x+1$} problem: new lower bounds on nontrivial cycle lengths.
>   Discrete Math. **118** (1993), 45--56.
> * [He23] Hercher, Christian, There are no Collatz $m$-cycles with $m \le 91$. J. Integer Seq.
>   **26** (2023), Article 23.3.5.
> * [Rh87] Rhin, Georges, Approximants de Padé et mesures d'irrationalité de $\log 2$, $\log 3$ et
>   $\log(2/3)$. Séminaire de Théorie des Nombres, Paris 1985–86, Progr. Math. **71**, Birkhäuser
>   (1987), 153--164.
> * [Wa26] Wang, Xinjun, Non-existence of Collatz $m$-cycles for $m \le 95$. Zenodo (2026).
>   [DOI](https://doi.org/10.5281/zenodo.21017296)
> * [Ma26] Mazur, Lech, Explicit positive-density Collatz convergence in logarithmic time.
>   Manuscript, version 2.1 (2026).
>   [PDF](https://proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf)
> * [Sh26] Shaik, Idris Ali, Positive density of Collatz convergence at every rate above
>   $3/\log(4/3)$. Preprint (2026). [DOI](https://doi.org/10.5281/zenodo.22871622)
> * [Lau26] Lau, Kenny, Explicit positive lower density for the Collatz Conjecture.
>   Preprint (2026). [hexagon:2610.00249](https://hexagonmath.org/2610.00249)
> * [Da26] Davis, Cinna, Quantitative refinements of explicit positive lower density for Collatz
>   convergence. Notes (2026).
>   [GitHub](https://github.com/1337isnot1337/collatz/blob/4cb67ce4ef9c614cda1f5d560f67f852877a957f/research/lau-density-constants.md)
> * [Ban26] Banthia, Rahil, Explicit positive density for Collatz convergence at
>   $1/2^{2^{2^{116}}}$. Lean formalization (2026).
>   [GitHub](https://github.com/anotb/collatz-density-116)

*Quoted from [FormalConjectures/Wikipedia/CollatzConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 11 research or textbook statements: 3 open and 8 solved. It also has 3 test statements and 1 API statement, counted here but not shown.

## `CollatzConjecture.collatz_conjecture`

Open: stated without proof.

> Now form a sequence beginning with any positive integer, where each subsequent term is obtained
> by applying the operation defined above to the previous term.
> The **Collatz conjecture** states that for any positive integer $n$, there exists a natural number
> $m$ such that the $m$-th term of the sequence is 1.

```lean
theorem collatz_conjecture (n : ℕ) (hn : n > 0) : ∃ m, collatzStep^[m] n = 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L78).

## `CollatzConjecture.collatz_conjecture_of_le_two_pow_71`

Solved: stated here without proof.

> Bařina (2025) [Ba25] computationally verified that every positive integer $n \le 2^{71}$
> eventually reaches $1$ under iteration of `collatzStep`.

```lean
theorem collatz_conjecture_of_le_two_pow_71 (n : ℕ) (hn : 0 < n) (hle : n ≤ 2 ^ 71) :
    ∃ k : ℕ, (collatzStep^[k]) n = 1
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L86).

## `CollatzConjecture.two_pow_71_lt_iterate`

Proved here.

> Conditional on Bařina's $2^{71}$ verification, every positive integer $n > 0$ whose trajectory
> has not yet reached $1$ passes through some iterate strictly exceeding $2^{71}$.

```lean
theorem two_pow_71_lt_iterate
    (hB : ∀ k : ℕ, 0 < k → k ≤ 2 ^ 71 → ∃ s, (collatzStep^[s]) k = 1)
    {n : ℕ} (hn : 0 < n) (h1 : ∀ s, (collatzStep^[s]) n ≠ 1) :
    ∃ t, 2 ^ 71 < (collatzStep^[t]) n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L95).

## `CollatzConjecture.exists_pos_hasLogTimeDensity`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-15-000013](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-15-000013).

> Mazur (2026) [Ma26]: a positive proportion of the positive integers reach $1$ in
> logarithmically many steps. There is a $c > 0$ such that for every $N$, at least
> $\lfloor cN \rfloor$ of the $n < N$ reach $1$ within $\lfloor 10.46 \log n \rfloor$ steps of
> `collatzStep`. Mazur gives an explicit $c$ and an explicit threshold $N_0$ and proves the bound
> for $N \ge N_0$; a smaller $c$ makes it hold for every $N$. Shaik (2026) [Sh26] proved positive
> lower density for every rate above $3/\log(4/3) \approx 10.428$.

```lean
theorem exists_pos_hasLogTimeDensity : ∃ c > 0, HasLogTimeDensity c
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L130).

## `CollatzConjecture.hasLogTimeDensity_163`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000043](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000043).

> Lau (2026) [Lau26, Corollary 1.2] proved the bound for every $N$ with
> $c = 1/2^{2^{2^{163}}}$. Lau counts odd $n$ and also bounds the number of accelerated steps;
> this is the ordinary-step consequence.

```lean
theorem hasLogTimeDensity_163 : HasLogTimeDensity (1 / 2 ^ 2 ^ 2 ^ 163)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L140).

## `CollatzConjecture.hasLogTimeDensity_116`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000043](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000043).

> Banthia (2026) [Ban26] raised the constant in `hasLogTimeDensity_163` to
> $1/2^{2^{2^{116}}}$, with a Lean proof. Lau's argument is run at fixed binary time, which lowers
> its 3-adic conductor, and the one-step seed is replaced by the multi-step seed of
> Davis (2026) [Da26, §7].

```lean
theorem hasLogTimeDensity_116 : HasLogTimeDensity (1 / 2 ^ 2 ^ 2 ^ 116)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 151](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L151).

## `CollatzConjecture.le_period_collatzShortcut`

Solved: stated here without proof.

> Eliahou (1993) [El93] and Bařina (2025) [Ba25]: any non-trivial cycle of the shortcut Collatz
> map `collatzShortcut` has period at least $217976794617$ (applying Eliahou's continued-fraction
> method at Bařina's $2^{71}$ verification bound).

```lean
theorem le_period_collatzShortcut (n : ℕ) (hn : 2 < n) (p : ℕ) (hp : 0 < p)
    (hcycle : (collatzShortcut^[p]) n = n) : 217976794617 ≤ p
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 166](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L166).

## `CollatzConjecture.diophantine_terminal`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-15-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-15-000008).

> Effective linear-form bound for $\log_2 3$ proved from Mathlib alone in the linked development,
> replacing Rhin's (1987) [Rh87] effective irrationality measure in the Collatz $m$-cycle argument:
> for $K \ge 2438425051595107335801557824$, the linear form $(K + L)\log 2 - K\log 3$ cannot lie
> strictly between $0$ and $100 \cdot 2^{1 - K / 2^{68}}$.

```lean
theorem diophantine_terminal (K L : ℕ) (hK : 2438425051595107335801557824 ≤ K)
    (h0 : 0 < ((K : ℝ) + L) * Real.log 2 - K * Real.log 3)
    (h1 : ((K : ℝ) + L) * Real.log 2 - K * Real.log 3 <
      100 * (2 : ℝ) ^ (1 - (K : ℝ) / 2 ^ 68)) :
    False
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 202](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L202).

## `CollatzConjecture.not_isMCycle_of_le_91_of_barina`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-15-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-15-000008).

> Hercher (2023) [He23]: conditional on Bařina's $2^{71}$ verification, there is no non-trivial
> Collatz $m$-cycle with $m \le 91$.

```lean
theorem not_isMCycle_of_le_91_of_barina
    (hB : ∀ k : ℕ, 0 < k → k ≤ 2 ^ 71 → ∃ s, (collatzStep^[s]) k = 1)
    (m : ℕ) (hm : m ≤ 91) (n : ℕ) (hn : 2 < n) :
    ¬ IsMCycle m n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 215](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L215).

## `CollatzConjecture.not_isMCycle_101`

Open: stated without proof.

> It is open whether a non-trivial Collatz $101$-cycle exists (for $m \le 91$, see Hercher (2023)
> [He23] and `not_isMCycle_of_le_91_of_barina`; for $m \le 95$, see Wang (2026) [Wa26]).

```lean
theorem not_isMCycle_101 (n : ℕ) (hn : 2 < n) : ¬ IsMCycle 101 n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 226](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L226).

## `CollatzConjecture.no_nontrivial_collatz_cycles`

Open: stated without proof.

> The cycle-free half of the Collatz conjecture: there are no non-trivial Collatz $m$-cycles for any
> $m \ge 1$.

```lean
theorem no_nontrivial_collatz_cycles (m n : ℕ) (hn : 2 < n) : ¬ IsMCycle m n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Wikipedia/CollatzConjecture.lean, line 234](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean#L234).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/CollatzConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/CollatzConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Collatz_conjecture)
