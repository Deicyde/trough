---
declaration: theorem
origin: cited
lean: Erdos451.erdos_451.lower_bound, Erdos451.erdos_451.upper_bound, Erdos451.erdos_451.variants.van_doorn_tang
statement: formalized
---

# Erdős Problem 451

> *References:*
> - [erdosproblems.com/451](https://www.erdosproblems.com/451)
> - [Er79d] Erdős, P., *Some unconventional problems in number theory*.
>   Acta Math. Acad. Sci. Hungar. (1979), 71–80.
> - [vDTa26] van Doorn, W. and Tang, Q., *Consecutive integers free of certain prime factors*.
>   [arXiv:2606.19863](https://arxiv.org/abs/2606.19863) (2026).

*Quoted from [FormalConjectures/ErdosProblems/451.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/451.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/451](https://www.erdosproblems.com/451).

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 6 test statements and 19 API statements, counted here but not shown.

## `Erdos451.erdos_451.lower_bound`

Solved: stated here without proof.

> Estimate $n_k$, the smallest integer $>2k$ such that
> $\prod_{1\leq i\leq k}(n_k-i)$ has no prime factor in $(k,2k)$.
>
> The lower-bound conjecture in [Er79d] asks whether $n_k>k^d$ for every constant $d$,
> for all sufficiently large $k$. Van Doorn and Tang [vDTa26] proved this.

```lean
theorem erdos_451.lower_bound :
    ∀ d : ℝ, 0 < d → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → (k : ℝ) ^ d < (least k : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/451.lean, line 273](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/451.lean#L273).

## `Erdos451.erdos_451.upper_bound`

Open: stated without proof.

> In [Er79d] Erdős writes that probably $n_k\lt e^{o(k)}$.
> Equivalently, for every $\epsilon>0$, we have $n_k\lt e^{\epsilon k}$ for all
> sufficiently large $k$.

```lean
theorem erdos_451.upper_bound :
    ∀ ε : ℝ, 0 < ε → ∃ K : ℕ, ∀ k : ℕ, K ≤ k →
    (least k : ℝ) < Real.exp (ε * (k : ℝ))
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/451.lean, line 283](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/451.lean#L283).

## `Erdos451.erdos_451.variants.van_doorn_tang`

Solved: stated here without proof.

> Van Doorn and Tang [vDTa26] proved that
> $n_k>\exp((\log k)^2/(20\log\log k))$ for all sufficiently large $k$.

```lean
theorem erdos_451.variants.van_doorn_tang :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k →
      Real.exp ((Real.log (k : ℝ)) ^ 2 /
        (20 * Real.log (Real.log (k : ℝ)))) < (least k : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/451.lean, line 293](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/451.lean#L293).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/451.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/451.lean)
- [erdosproblems.com/451](https://www.erdosproblems.com/451)
