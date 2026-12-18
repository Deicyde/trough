---
declaration: theorem
origin: cited
lean: Erdos496.erdos_496, Erdos496.erdos_496.variants.without_positive_coefficient
statement: formalized
---

# Erdős Problem 496

> *References:*
> - [erdosproblems.com/496](https://www.erdosproblems.com/496)
> - [Ma89] Margulis, G. A., Discrete subgroups and ergodic theory.
>   Number theory, trace formulas and discrete groups (Oslo, 1987) (1989), 377–398.

*Quoted from [FormalConjectures/ErdosProblems/496.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/496.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/496](https://www.erdosproblems.com/496).

The file states 2 research or textbook statements: 1 solved and 1 textbook result.

## `Erdos496.erdos_496`

Solved: stated here without proof.

> Let $\alpha \in \mathbb{R}$ be irrational and $\epsilon>0$. Are there positive integers
> $x,y,z$ such that $\lvert x^2+y^2-z^2\alpha\rvert \lt \epsilon$?
>
> This is true, and was proved by Margulis [Ma89].
> We require $\alpha>0$, so the quadratic form is indefinite. Without this restriction,
> nonpositive coefficients give values at least $2$ for positive $x,y$.

```lean
theorem erdos_496 : ∀ α : ℝ, 0 < α → Irrational α → ∀ ε : ℝ, 0 < ε →
      ∃ x y z : ℕ, 0 < x ∧ 0 < y ∧ 0 < z ∧
        |(x : ℝ) ^ 2 + (y : ℝ) ^ 2 - (z : ℝ) ^ 2 * α| < ε
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/496.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/496.lean#L42).

## `Erdos496.erdos_496.variants.without_positive_coefficient`

Textbook result, proved here.

> Without the restriction $\alpha>0$, the displayed question has a negative answer:
> $\alpha=-\sqrt{2}$ and $\epsilon=1$ give a counterexample.

```lean
theorem erdos_496.variants.without_positive_coefficient : ¬ (∀ α : ℝ, Irrational α → ∀ ε : ℝ, 0 < ε →
      ∃ x y z : ℕ, 0 < x ∧ 0 < y ∧ 0 < z ∧
        |(x : ℝ) ^ 2 + (y : ℝ) ^ 2 - (z : ℝ) ^ 2 * α| < ε)
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/496.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/496.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/496.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/496.lean)
- [erdosproblems.com/496](https://www.erdosproblems.com/496)
