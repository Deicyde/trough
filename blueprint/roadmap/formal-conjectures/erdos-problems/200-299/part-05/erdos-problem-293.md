---
declaration: theorem
origin: cited
lean: Erdos293.erdos_293.lower_bound, Erdos293.erdos_293.upper_bound
statement: formalized
---

# Erdős Problem 293

> *References:*
> - [erdosproblems.com/293](https://www.erdosproblems.com/293)
> - Wouter van Doorn and Quanyu Tang, *The smallest denominator not contained in a unit fraction
>   decomposition of 1 with fixed length*, [arXiv:2512.22083v2](https://arxiv.org/abs/2512.22083v2).
> - [BvD] T. F. Bloom and W. van Doorn, *Optimal bounds for the length and number of
>   unit fraction representations*, Theorem 3 and Appendix A.
>   [Paper](https://www.erdosproblems.com/static/UnitFractions.pdf).

*Quoted from [FormalConjectures/ErdosProblems/293.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/293.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/293](https://www.erdosproblems.com/293).

The file states 2 research or textbook statements: 2 solved. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Erdos293.erdos_293.lower_bound`

Solved: stated here without proof.

> Let $k\geq 1$ and let $v(k)$ be the minimal integer greater than $1$ which does not appear
> as some $n_i$ in a solution to
> $1=\frac{1}{n_1}+\cdots+\frac{1}{n_k}$
> with $1\leq n_1\lt \cdots\lt n_k$. Estimate the growth of $v(k)$.
>
> The restriction $v(k)>1$ follows [BvD, Theorem 3], since $1$ cannot occur for $k>1$.
> Bloom and van Doorn [BvD] give an exposition of OpenAI's proof that $\log\log v(k)\gg k$.

```lean
theorem erdos_293.lower_bound : DoubleExponentialLowerBound
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/293.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/293.lean#L76).

## `Erdos293.erdos_293.upper_bound`

Solved: stated here without proof.

> The complementary classical bound $\log\log v(k)\ll k$ [BvD, Appendix A].

```lean
theorem erdos_293.upper_bound :
    ∃ C : ℝ, 0 < C ∧ ∃ K : ℕ, 1 ≤ K ∧
      ∀ k : ℕ, K ≤ k → ∃ m : ℕ, IsFirstMissing k m ∧
        (m : ℝ) ≤ Real.exp (Real.exp (C * (k : ℝ)))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/293.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/293.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/293.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/293.lean)
- [erdosproblems.com/293](https://www.erdosproblems.com/293)
