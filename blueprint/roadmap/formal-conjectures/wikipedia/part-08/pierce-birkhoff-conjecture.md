---
declaration: theorem
origin: cited
lean: PierceBirkhoff.pierce_birkhoff_conjecture, PierceBirkhoff.pierce_birkhoff_conjecture_dim_one, PierceBirkhoff.pierce_birkhoff_conjecture_dim_two
statement: formalized
---

# Pierce–Birkhoff conjecture

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Pierce%E2%80%93Birkhoff_conjecture)
> - [LLR26] Zehua Lai, Lek-Heng Lim, and Junyu Ren, *Pierce-Birkhoff conjecture is false*,
>   [arXiv:2609.10420](https://arxiv.org/abs/2609.10420) (2026).
>
> The Pierce-Birkhoff conjecture asserts that any piecewise-polynomial function can be expressed
> as a maximum of finite minima of finite collections of polynomials. It was first stated in 1956
> by Garrett Birkhoff and Richard S. Pierce, though the modern rigorous formulation is due to
> Melvin Henriksen and John R. Isbell.
>
> The conjecture has been proved for `n = 1` and `n = 2` by Louis Mahé.

*Quoted from [FormalConjectures/Wikipedia/PierceBirkhoff.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PierceBirkhoff.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved.

## `PierceBirkhoff.pierce_birkhoff_conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000027](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000027).

> The Pierce-Birkhoff conjecture asserted that for every real piecewise-polynomial function
> `f : ℝⁿ → ℝ`, there exists a finite set of polynomials `gᵢⱼ ∈ ℝ[x₁, ..., xₙ]` such that
> `f = supᵢ infⱼ(gᵢⱼ)`. This is false: Lai, Lim, and Ren [LLR26] constructed a 30-dimensional
> piecewise-quadratic counterexample on `ℝ³⁰ ≃ S²(ℝ⁵) × S²(ℝ⁵)`, formalized directly against
> `IsPiecewiseMvPolynomial` and the finite max-of-min normal form below.

```lean
theorem pierce_birkhoff_conjecture :
    ¬ ∀ {n : ℕ} (f : (Fin n → ℝ) → ℝ),
      IsPiecewiseMvPolynomial f →
      ∃ (ι κ : Type) (g : ι → κ → MvPolynomial (Fin n) ℝ), Finite ι ∧ Finite κ ∧
        ∀ x, f x = ⨆ i, ⨅ j, MvPolynomial.eval x (g i j)
```

Category `research solved`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md). Declared in [FormalConjectures/Wikipedia/PierceBirkhoff.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PierceBirkhoff.lean#L96).

## `PierceBirkhoff.pierce_birkhoff_conjecture_dim_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000085](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000085).

> The Pierce-Birkhoff conjecture holds for `n = 1`.
> This was proved by Louis Mahé.

```lean
theorem pierce_birkhoff_conjecture_dim_one (f : ℝ → ℝ)
    (hf : IsPiecewisePolynomial f) :
    ∃ (ι κ : Type) (g : ι → κ → Polynomial ℝ), Finite ι ∧ Finite κ ∧
      ∀ x, f x = ⨆ i, ⨅ j, Polynomial.eval x (g i j)
```

Category `research solved`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md). Declared in [FormalConjectures/Wikipedia/PierceBirkhoff.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PierceBirkhoff.lean#L110).

## `PierceBirkhoff.pierce_birkhoff_conjecture_dim_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000066&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000066&version=1).

> The Pierce-Birkhoff conjecture holds for `n = 2`.
> This was proved by Louis Mahé.

```lean
theorem pierce_birkhoff_conjecture_dim_two
    (f : (Fin 2 → ℝ) → ℝ) (hf : IsPiecewiseMvPolynomial f) :
    ∃ (ι κ : Type) (g : ι → κ → MvPolynomial (Fin 2) ℝ), Finite ι ∧ Finite κ ∧
      ∀ x, f x = ⨆ i, ⨅ j, MvPolynomial.eval x (g i j)
```

Category `research solved`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md). Declared in [FormalConjectures/Wikipedia/PierceBirkhoff.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PierceBirkhoff.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PierceBirkhoff.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PierceBirkhoff.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Pierce%E2%80%93Birkhoff_conjecture)
