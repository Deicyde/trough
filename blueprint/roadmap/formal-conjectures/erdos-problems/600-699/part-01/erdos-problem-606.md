---
declaration: theorem
origin: cited
lean: Erdos606.erdos_606, Erdos606.erdos_606.variants.lower_bound, Erdos606.erdos_606.variants.interval
statement: formalized
---

# Erdős Problem 606

> *References:*
> - [erdosproblems.com/606](https://www.erdosproblems.com/606)
> - [ErSa88] Salamon, Peter and Erdős, Paul,
>   [The solution to a problem of Grünbaum](https://doi.org/10.4153/CMB-1988-020-2).
>   Canad. Math. Bull. (1988), 129-138.

*Quoted from [FormalConjectures/ErdosProblems/606.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/606.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/606](https://www.erdosproblems.com/606).

The file states 3 research or textbook statements: 3 solved. It also has 3 test statements, counted here but not shown.

## `Erdos606.erdos_606`

Solved: stated here without proof.

> Given any $n$ distinct points in $\mathbb{R}^2$ let $f(n)$ count the number of distinct
> lines determined by these points. For all sufficiently large $n$, what are the possible
> values of $f(n)$?
>
> A question of Grünbaum. Solved (for all sufficiently large $n$) completely by Erdős
> and Salamon [ErSa88].

```lean
theorem erdos_606 : possibleLineCounts =ᶠ[Filter.atTop] erdos_606.answer
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/606.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/606.lean#L68).

## `Erdos606.erdos_606.variants.lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-09-02-000005](https://palomar-registry.org/entry.html?id=PALOMAR-2026-09-02-000005).

> The Sylvester-Gallai theorem implies that if $f(n)>1$ then $f(n)\geq n$.

```lean
theorem erdos_606.variants.lower_bound :
    ∀ n m : ℕ, m ∈ possibleLineCounts n → 1 < m → n ≤ m
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/606.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/606.lean#L76).

## `Erdos606.erdos_606.variants.interval`

Solved: stated here without proof.

> Erdős showed that, for some constant $c>0$, all integers in
> $[cn^{3/2},\binom{n}{2}]$ are possible except $\binom{n}{2}-1$ and $\binom{n}{2}-3$.
> We take $n\geq 2$, so at least one line is determined.

```lean
theorem erdos_606.variants.interval :
    ∃ c : ℝ, 0 < c ∧ ∀ n : ℕ, 2 ≤ n → ∀ m : ℕ,
      c * (n : ℝ) ^ (3 / 2 : ℝ) ≤ m → m ≤ n.choose 2 →
      (m ∈ possibleLineCounts n ↔ m ≠ n.choose 2 - 1 ∧ m ≠ n.choose 2 - 3)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/606.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/606.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/606.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/606.lean)
- [erdosproblems.com/606](https://www.erdosproblems.com/606)
