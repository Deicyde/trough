---
declaration: theorem
origin: cited
lean: Arxiv.«2611.00397».krzyz_conjecture
statement: formalized
---

# Krzyż's conjecture

> If $f$ is holomorphic on the unit disc, bounded in modulus by one, and has no zeros, then Krzyż's
> conjecture says that every Taylor coefficient of positive order has modulus at most $2 / e$. The
> bound is attained by $\exp(-(1 - z^n) / (1 + z^n))$. The conjecture is known for the first few
> coefficients, and the cited paper treats the seventh.
>
> *Reference:* [arxiv/2611.00397](https://arxiv.org/abs/2611.00397)
> **Krzyż's conjecture for the seventh coefficient**
> by *Xiaohui Xie*

*Quoted from [FormalConjectures/Arxiv/2611.00397/KrzyzConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.00397/KrzyzConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2611.00397».krzyz_conjecture`

Open: stated without proof.

> **Krzyż's conjecture.** A zero-free holomorphic function on the unit disc bounded by one has
> all Taylor coefficients of positive order bounded in modulus by $2 / e$.

```lean
theorem krzyz_conjecture {f : ℂ → ℂ} (hf : DifferentiableOn ℂ f (Metric.ball 0 1))
    (hbound : ∀ z ∈ Metric.ball (0 : ℂ) 1, ‖f z‖ ≤ 1)
    (hne : ∀ z ∈ Metric.ball (0 : ℂ) 1, f z ≠ 0) {n : ℕ} (hn : 1 ≤ n) :
    ‖iteratedDeriv n f 0‖ / n.factorial ≤ 2 / Real.exp 1
```

Category `research open`; AMS [30 Functions of a complex variable](../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/Arxiv/2611.00397/KrzyzConjecture.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.00397/KrzyzConjecture.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.00397/KrzyzConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.00397/KrzyzConjecture.lean)
- [arxiv/2611.00397](https://arxiv.org/abs/2611.00397)
