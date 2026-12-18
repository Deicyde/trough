---
declaration: theorem
origin: cited
lean: Erdos1117.erdos_1117.part.a, Erdos1117.erdos_1117.part.b
statement: formalized
---

# Erdős Problem 1117

> *References:*
> - [erdosproblems.com/1117](https://www.erdosproblems.com/1117)
> - [GlPa24] Glücksam, Adi and Pardo-Simón, Leticia, An approximate solution to Erdős' maximum modulus
>   points problem. J. Math. Anal. Appl. (2024), Paper No. 127768, 20.
> - [Ha74] Hayman, W. K., Research problems in function theory: new problems. (1974), 155--180.
> - [HePi68] Herzog, F. and Piranian, G., The counting function for points of maximum modulus. (1968),
>   240--243.

*Quoted from [FormalConjectures/ErdosProblems/1117.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1117.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1117](https://www.erdosproblems.com/1117).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos1117.erdos_1117.part.a`

Solved: stated here without proof.

> Let $f(z)$ be an entire function which is not a monomial. Let $\nu(r)$ count the number of $z$ with
> $\lvert z\rvert=r$ such that $\lvert f(z)\rvert=\max_{\lvert z\rvert=r}\lvert f(z)\rvert$. (This is
> a finite quantity if $f$ is not a monomial.)
>
> Is it possible for
>
> $$\limsup \nu(r)=\infty?$$
>
> This is Problem 2.16 in [Ha74], where it is attributed to Erdős.
> The answer to the first question is yes, as shown by Herzog and Piranian [HePi68].

```lean
theorem erdos_1117.part.a :
    ∃ f : ℂ → ℂ, Differentiable ℂ f ∧
    (¬ ∃ (c : ℂ) (n : ℕ), ∀ z, f z = c * z ^ n) ∧
    ∀ N : ℕ, ∃ᶠ r : ℝ in atTop,
      {z | ‖z‖ = r ∧ ‖f z‖ = sSup ((norm ∘ f) '' Metric.sphere 0 r)}.ncard ≥ N
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1117.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1117.lean#L50).

## `Erdos1117.erdos_1117.part.b`

Open: stated without proof.

> Is it possible for
>
> $$\liminf \nu(r)=\infty?$$
>
> The second question is still open, although an 'approximate' affirmative answer is given by
> Glücksam and Pardo-Simón [GlPa24].

```lean
theorem erdos_1117.part.b :
    ∃ f : ℂ → ℂ, Differentiable ℂ f ∧
    (¬ ∃ (c : ℂ) (n : ℕ), ∀ z, f z = c * z ^ n) ∧
    Tendsto (fun r : ℝ ↦ {z | ‖z‖ = r ∧ ‖f z‖ = sSup ((norm ∘ f) '' Metric.sphere 0 r)}.ncard)
      atTop atTop
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1117.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1117.lean#L64).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1117.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1117.lean)
- [erdosproblems.com/1117](https://www.erdosproblems.com/1117)
