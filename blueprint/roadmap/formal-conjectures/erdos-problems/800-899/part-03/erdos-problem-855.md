---
declaration: theorem
origin: cited
lean: Erdos855.erdos_855, Erdos855.erdos_855.variants.riemann_hypothesis, Erdos855.erdos_855.variants.riemann_hypothesis_exceptions
statement: formalized
---

# Erdős Problem 855

> *References:*
> - [erdosproblems.com/855](https://www.erdosproblems.com/855)
> - [CEFVV25] Chahal, B., Elma, E., Fellini, N., Vatwani, A. and Vo, D. N. T., *On the second
>   Hardy–Littlewood conjecture*. [arXiv:2503.02766](https://arxiv.org/abs/2503.02766) (2025).
>   Published in Acta Arith. (2026), doi:10.4064/aa250808-4-11. Statement numbers below refer to
>   the arXiv version.
>
> This is an "eventually" formulation of the Second Hardy–Littlewood conjecture.

*Quoted from [FormalConjectures/ErdosProblems/855.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/855.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/855](https://www.erdosproblems.com/855).

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Erdos855.erdos_855`

Open: stated without proof.

> Erdős Problem 855 (Segal's conjecture): $\pi(x + y) \le \pi(x) + \pi(y)$
> for all sufficiently large $x, y$, i.e. for all $x, y \ge N$ for some $N$.

```lean
theorem erdos_855 :
    ∀ᶠ (xy : ℕ × ℕ) in atTop ×ˢ atTop, π (xy.1 + xy.2) ≤ π xy.1 + π xy.2
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/855.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/855.lean#L46).

## `Erdos855.erdos_855.variants.riemann_hypothesis`

Solved: stated here without proof.

> Assuming the Riemann Hypothesis, Chahal, Elma, Fellini, Vatwani and Vo [CEFVV25, Corollary 1.2]
> showed that for every $\varepsilon > 0$ there is $x_\varepsilon$ such that
> $\pi(x + y) \le \pi(x) + \pi(y)$ for all integers $x \ge x_\varepsilon$ and
>
> $$
>   \frac{(2 + \varepsilon) x^{1/2} \log^2 x}{8\pi} \le y \le x.
> $$
>
> The restriction $y \le x$ loses nothing since the inequality is symmetric in $x$ and $y$. This
> does not settle `erdos_855`, which also asks about $y$ below $x^{1/2} \log^2 x$.

```lean
theorem erdos_855.variants.riemann_hypothesis (hRH : RiemannHypothesis) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ x : ℕ in atTop, ∀ y : ℕ,
      (2 + ε) * Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi) ≤ y → y ≤ x →
        π (x + y) ≤ π x + π y
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/855.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/855.lean#L61).

## `Erdos855.erdos_855.variants.riemann_hypothesis_exceptions`

Solved: stated here without proof.

> Assuming the Riemann Hypothesis, Chahal, Elma, Fellini, Vatwani and Vo [CEFVV25, Corollary 1.5]
> showed that the number of exceptions is small:
>
> $$
>   \#\{2 \le y \le x \le X : \pi(x + y) > \pi(x) + \pi(y)\} \ll X^{3/2} \log^2 X.
> $$

```lean
theorem erdos_855.variants.riemann_hypothesis_exceptions (hRH : RiemannHypothesis) :
    (fun X : ℕ => ((((Finset.Icc 2 X ×ˢ Finset.Icc 2 X).filter fun p : ℕ × ℕ =>
        p.2 ≤ p.1 ∧ π p.1 + π p.2 < π (p.1 + p.2)).card : ℕ) : ℝ)) =O[atTop]
      fun X : ℕ => (X : ℝ) ^ (3 / 2 : ℝ) * Real.log X ^ 2
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/855.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/855.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/855.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/855.lean)
- [erdosproblems.com/855](https://www.erdosproblems.com/855)
