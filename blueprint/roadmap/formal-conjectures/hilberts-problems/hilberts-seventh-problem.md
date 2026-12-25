---
declaration: theorem
origin: cited
lean: Hilbert7.hilbert_7th_problem, Hilbert7.hilbert_7th_problem_real
statement: formalized
---

# Hilbert's seventh problem

> One of the problems on Hilbert's list of 1900.
>
> Hilbert asks whether the power $\alpha^\beta$ is transcendental for an algebraic base
> $\alpha \neq 0, 1$ and an algebraic irrational exponent $\beta$. He names $2^{\sqrt{2}}$ and $e^{\pi} = i^{-2i}$ as
> examples.
>
> The problem was solved independently by Aleksandr Gelfond and Theodor Schneider in 1934.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Hilbert%27s_seventh_problem)
> - [Gelfond 1934](https://zbmath.org/?format=complete&q=an:0009.05302)
> - [Schneider 1934](https://zbmath.org/?format=complete&q=an:0010.10501)
> - [Wikipedia: Gelfond–Schneider theorem](https://en.wikipedia.org/wiki/Gelfond%E2%80%93Schneider_theorem)

*Quoted from [FormalConjectures/HilbertProblems/7.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/HilbertProblems/7.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved.

## `Hilbert7.hilbert_7th_problem`

Solved: stated here without proof.

> Hilbert's seventh problem, also known as the Gelfond–Schneider theorem: If $a$ is algebraic with
> $a \neq 0, 1$ and if $b$ is algebraic and irrational, then every value of the complex power $a^b$
> is transcendental.

```lean
theorem hilbert_7th_problem
  (a b : ℂ)
  (ha : IsAlgebraic ℚ a) (ha0 : a ≠ 0) (ha1 : a ≠ 1)
  (hb : IsAlgebraic ℚ b) (hb' : ∀ q : ℚ, (q : ℂ) ≠ b) :
  ∀ w : ℂ, Complex.exp w = a → Transcendental ℚ (Complex.exp (b * w))
```

Category `research solved`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/HilbertProblems/7.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/HilbertProblems/7.lean#L48).

## `Hilbert7.hilbert_7th_problem_real`

Solved: stated here without proof.

> Real form of Hilbert's seventh problem: If $a$ is algebraic with $0 < a$, $a \neq 1$ and $b$
> algebraic and irrational, then the real power $a^b$ is transcendental.
>
> For irrational $b$, a negative $a$ has no real power $a^b$, so the real statement needs $0 < a$.

```lean
theorem hilbert_7th_problem_real
  (a b : ℝ)
  (ha : IsAlgebraic ℚ a) (ha0 : 0 < a) (ha1 : a ≠ 1)
  (hb : IsAlgebraic ℚ b) (hb' : Irrational b) :
  Transcendental ℚ (a ^ b)
```

Category `research solved`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/HilbertProblems/7.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/HilbertProblems/7.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/HilbertProblems/7.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/HilbertProblems/7.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Hilbert%27s_seventh_problem)
