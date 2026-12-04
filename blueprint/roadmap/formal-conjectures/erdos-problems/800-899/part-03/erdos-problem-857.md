---
declaration: theorem
origin: cited
lean: Erdos857.erdos_857, Erdos857.erdos_857.variants.asymptotic
statement: formalized
---

# Erdős Problem 857

> *References:*
> - [erdosproblems.com/857](https://www.erdosproblems.com/857)
> - [Er70] Erdős, P., *Some extremal problems in combinatorial number theory*. Mathematical Essays
>   Dedicated to A. J. Macintyre (1970), 123-133. [PDF](https://www.renyi.hu/~p_erdos/1970-21.pdf)
> - [BHL26] Bucić, M., He, F. and Lee, H., *Proof of the Erdős-Szemerédi sunflower conjecture*.
>   [arXiv:2610.26686](https://arxiv.org/abs/2610.26686) (2026).

*Quoted from [FormalConjectures/ErdosProblems/857.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/857.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/857](https://www.erdosproblems.com/857).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos857.erdos_857`

Solved: stated here without proof.

> Let $m=m(n,k)$ be minimal such that in any collection of sets
> $A_1,\ldots,A_m\subseteq \{1,\ldots,n\}$ there must exist a sunflower of size $k$ - that is, some
> collection of $k$ of the $A_i$ which pairwise have the same intersection.
>
> Estimate $m(n,k)$. In particular, is it true that, for some $c_k>0$,
>
> $$m(n,k) \leq (2-c_k)^n?$$
>
> The bound is stated for all large $n$: $m(1,3) = 3 > 2 - c$ for every $c > 0$.
> Bucić, He and Lee [BHL26] proved it for every $k \geq 3$.

```lean
theorem erdos_857 :
    ∀ k : ℕ, 3 ≤ k → ∃ c : ℝ, 0 < c ∧
      ∀ᶠ n : ℕ in atTop, (m n k : ℝ) ≤ (2 - c) ^ n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/857.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/857.lean#L56).

## `Erdos857.erdos_857.variants.asymptotic`

Open: stated without proof.

> Estimate $m(n,k)$, or better give an asymptotic formula.

```lean
theorem erdos_857.variants.asymptotic :
    ∀ k : ℕ, 3 ≤ k →
      Tendsto (fun n : ℕ => (m n k : ℝ) / erdos_857.variants.asymptotic.answer k n) atTop
        (nhds 1)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/857.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/857.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/857.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/857.lean)
- [erdosproblems.com/857](https://www.erdosproblems.com/857)
