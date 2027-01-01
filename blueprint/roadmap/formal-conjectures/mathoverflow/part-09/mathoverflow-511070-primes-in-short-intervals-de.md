---
declaration: theorem
origin: cited
lean: Mathoverflow511070.mathoverflow_511070
statement: formalized
---

# Mathoverflow 511070: Primes in short intervals determined by the Euler–Mascheroni constant

> Let $\gamma$ be the Euler–Mascheroni constant. This file formalizes the mathematical question of
> whether, for every real $x\ge 2$, there is a prime $p$ with
> $x-2e^{-\gamma}(\ln x)^2\lt p\le x$.
> The source also asks whether this statement is plausible under probabilistic models of the primes;
> that heuristic question is not formalized here.
>
> *References:*
> - [mathoverflow/511070](https://mathoverflow.net/questions/511070).
> - Asked by [*Bogdan Grechuk*](https://mathoverflow.net/users/89064/bogdan-grechuk).

*Quoted from [FormalConjectures/Mathoverflow/511070.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511070.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow511070.mathoverflow_511070`

Open: stated without proof.

> For every real $x\ge 2$, is there a prime $p$ satisfying
> $x-2e^{-\gamma}(\ln x)^2\lt p\le x$, where $\gamma$ is the Euler–Mascheroni constant?

```lean
theorem mathoverflow_511070 :
    ∀ x : ℝ, 2 ≤ x → ∃ p : ℕ, p.Prime ∧
      x - 2 * Real.exp (-Real.eulerMascheroniConstant) * (Real.log x) ^ 2 < (p : ℝ) ∧
      (p : ℝ) ≤ x
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/511070.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511070.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/511070.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511070.lean)
- [mathoverflow/511070](https://mathoverflow.net/questions/511070)
