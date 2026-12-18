---
declaration: theorem
origin: cited
lean: Erdos336.erdos_336, Erdos336.erdos_336.variants.known_bounds
statement: formalized
---

# Erdős Problem 336

> *References:*
> - [erdosproblems.com/336](https://www.erdosproblems.com/336)
> - [ErGr80b] Erdős, P. and Graham, R. L., *On bases with an exact order*.
>   Acta Arith. (1980), 201-207.
> - [Gr88] Grekos, Georges, *Sur l'ordre d'une base additive*. ([1988?]), Exp. No. 31, 13.
> - [Na93] Nash, John C. M., *Some applications of a theorem of M. Kneser*.
>   J. Number Theory (1993), 1-8.

*Quoted from [FormalConjectures/ErdosProblems/336.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/336.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/336](https://www.erdosproblems.com/336).

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 1 test statement and 20 API statements, counted here but not shown.

## `Erdos336.erdos_336`

Open: stated without proof.

> For $r\geq 2$ let $h(r)$ be the maximal finite $k$ such that there exists a basis
> $A\subseteq \mathbb{N}$ of order $r$ (so every large integer is the sum of at most $r$
> integers from $A$) and exact order $k$ (so every large integer is the sum of exactly $k$
> integers from $A$).
>
> Find the value of $\lim_r \frac{h(r)}{r^2}$.
>
> Exact order means the least such $k$. `IsH336` requires an attained maximum for every
> $r \geq 2$, and `Erdos336Answer` includes its existence to avoid a vacuous limit statement.

```lean
theorem erdos_336 : Erdos336Answer erdos_336.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/336.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/336.lean#L88).

## `Erdos336.erdos_336.variants.known_bounds`

Solved: stated here without proof.

> The best known bounds are $1/3 \leq \liminf_r h(r)/r^2$ and
> $\limsup_r h(r)/r^2 \leq 1/2$. The lower bound is due to Grekos [Gr88],
> and the upper bound to Nash [Na93].

```lean
theorem erdos_336.variants.known_bounds :
    (∃ h : ℕ → ℕ, IsH336 h) ∧
      ∀ h : ℕ → ℕ, IsH336 h → ∀ ε > (0 : ℝ), ∀ᶠ r : ℕ in Filter.atTop,
        1 / 3 - ε ≤ (h r : ℝ) / (r : ℝ) ^ 2 ∧
          (h r : ℝ) / (r : ℝ) ^ 2 ≤ 1 / 2 + ε
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/336.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/336.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/336.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/336.lean)
- [erdosproblems.com/336](https://www.erdosproblems.com/336)
