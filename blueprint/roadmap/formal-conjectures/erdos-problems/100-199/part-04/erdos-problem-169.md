---
declaration: theorem
origin: cited
lean: Erdos169.erdos_169, Erdos169.erdos_169.variants.finite_extremal_sums, Erdos169.erdos_169.variants.uniform_tail, Erdos169.erdos_169.lower_bound, Erdos169.erdos_169.variants.improve_half
statement: formalized
---

# Erdős Problem 169

> *References:*
> - [erdosproblems.com/169](https://www.erdosproblems.com/169)
> - [Er80] Erdős, Paul, *A survey of problems in combinatorial number theory*.
>   Ann. Discrete Math. 6 (1980), 89–115, p. 92.
> - [Ge77] Gerver, Joseph L., *The sum of the reciprocals of a set of integers with no arithmetic
>   progression of k terms*. Proc. Amer. Math. Soc. 62 (1977), 211–214.

*Quoted from [FormalConjectures/ErdosProblems/169.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/169](https://www.erdosproblems.com/169).

The file states 5 research or textbook statements: 2 open and 3 solved. It also has 1 API statement, counted here but not shown.

## `Erdos169.erdos_169`

Open: stated without proof.

> Does $f(k)/\log W(k)$ tend to infinity as $k\to\infty$, where $W(k)$ is the
> two-colour van der Waerden number?

```lean
theorem erdos_169 :
    Tendsto (fun k ↦ f k / ENNReal.ofReal (Real.log (Erdos138.W k))) atTop (𝓝 ⊤)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/169.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean#L63).

## `Erdos169.erdos_169.variants.finite_extremal_sums`

Solved: stated here; a Lean proof assuming `Erdos3.erdos_3` is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000016&version=1).

> For every $k \geq 3$, the extremal reciprocal sum $f(k)$ is finite.
> By Gerver [Ge77], finiteness for all these lengths is equivalent to Erdős Problem 3,
> which has been solved.

```lean
theorem erdos_169.variants.finite_extremal_sums :
    ∀ k : ℕ, 3 ≤ k → f k < ⊤
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/169.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean#L76).

## `Erdos169.erdos_169.variants.uniform_tail`

Solved: stated here; a Lean proof assuming `Erdos3.erdos_3` is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000016&version=1).

> In [Er80], Erdős asks whether, for each $k \geq 3$ and $\varepsilon > 0$, the
> reciprocal sum of any admissible set is below $\varepsilon$ when all its terms
> are sufficiently large, uniformly over the set. The cutoff also handles the empty set.
>
> The answer is yes. By the separated-block argument of Gerver [Ge77], this follows
> from the affirmative solution of Erdős Problem 3.

```lean
theorem erdos_169.variants.uniform_tail :
    ∀ k : ℕ, 3 ≤ k → ∀ ε : ℝ, 0 < ε →
      ∃ N : ℕ, ∀ A : Set ℕ, 0 ∉ A → A.IsAPOfLengthFree k →
        (∀ n ∈ A, N ≤ n) → reciprocalSum A < ENNReal.ofReal ε
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/169.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean#L92).

## `Erdos169.erdos_169.lower_bound`

Solved: stated here without proof.

> Gerver [Ge77] proved that $f(k)\geq (1-o(1))k\log k$ as $k\to\infty$.

```lean
theorem erdos_169.lower_bound :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ k : ℕ in atTop,
      ENNReal.ofReal ((1 - ε) * (k : ℝ) * Real.log k) ≤ f k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/169.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean#L102).

## `Erdos169.erdos_169.variants.improve_half`

Open: stated without proof.

> Can the lower bound $f(k)\geq \frac{1}{2}\log W(k)$ be improved to
> $f(k)\geq c\log W(k)$ for some fixed $c>1/2$ and all sufficiently large $k$?

```lean
theorem erdos_169.variants.improve_half :
    ∃ c : ℝ, 1 / 2 < c ∧ ∀ᶠ k : ℕ in atTop,
      ENNReal.ofReal (c * Real.log (Erdos138.W k)) ≤ f k
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/169.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/169.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/169.lean)
- [erdosproblems.com/169](https://www.erdosproblems.com/169)
