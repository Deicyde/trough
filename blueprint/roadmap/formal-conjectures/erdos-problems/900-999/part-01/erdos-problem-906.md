---
declaration: theorem
origin: cited
lean: Erdos906.erdos_906
statement: formalized
---

# Erdős Problem 906

> *References:*
> - [erdosproblems.com/906](https://www.erdosproblems.com/906)
> - [Hou26] E. Hou, *Cofinite Zeros of High Derivatives* (2026),
>   [arXiv:2607.20816](https://arxiv.org/abs/2607.20816).

*Quoted from [FormalConjectures/ErdosProblems/906.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/906.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/906](https://www.erdosproblems.com/906).

The file states 1 research or textbook statement: 1 solved.

## `Erdos906.erdos_906`

Solved: stated here without proof.

> Does there exist an entire non-zero transcendental function `f : ℂ → ℂ` such that for any
> sequence `n₀ < n₁ < ...`, `{ z | ∃ k, iteratedDeriv (n k) f z = 0 }` is dense?
>
> The answer is yes: Hou [Hou26] constructed a transcendental entire function of order two with
> the stronger property that every nonempty open subset of ℂ contains a zero of $f^{(n)}$ for all
> sufficiently large `n`; a strictly increasing sequence is unbounded, so this implies the
> dense-set property for every strictly increasing sequence.

```lean
theorem erdos_906 : ∃ f : ℂ → ℂ, Transcendental (Polynomial ℂ) f ∧
    Differentiable ℂ f ∧ ∀ n : ℕ → ℕ, StrictMono n →
    Dense { z | ∃ k, iteratedDeriv (n k) f z = 0 }
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/906.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/906.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/906.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/906.lean)
- [erdosproblems.com/906](https://www.erdosproblems.com/906)
