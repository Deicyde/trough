---
declaration: theorem
origin: cited
lean: Erdos514.erdos_514.parts.i, Erdos514.erdos_514.variants.hayman, Erdos514.erdos_514.parts.iii, Erdos514.erdos_514.variants.fixed_comparison, Erdos514.erdos_514.variants.length_bound
statement: formalized
---

# Erdős Problem 514

> *References:*
> - [erdosproblems.com/514](https://www.erdosproblems.com/514)
> - [Ha60] Hayman, W. K., *On the growth of integral functions on asymptotic paths*. J. Indian
>   Math. Soc. (N.S.) 24 (1960), 251--264.
> - [HaLi18] Hayman, W. K. and Lingham, E. F., *Research problems in function theory*.
>   [arXiv:1809.07200](https://arxiv.org/abs/1809.07200) (2018), Problem 2.6.
> - [LRW84] Lewis, J. L., Rossi, J. and Weitsman, A., *On the growth of subharmonic functions
>   along paths*. Ark. Mat. 22 (1984), 109--119.
>   [DOI](https://doi.org/10.1007/BF02384375).
> - [Wu85] Wu, J.-M., *Length of paths for subharmonic functions*. J. London Math. Soc. (2)
>   32 (1985), 497--505, Theorem B. [DOI](https://doi.org/10.1112/jlms/s2-32.3.497).
> - [He26] HongJin HE, [external Lean 4 proof of part (i)](https://github.com/hongjin-he/erdos-lean/blob/b932841ff3d80f369a5a9308b6b3e88a78dd37ee/ErdosLean/Erdos514/Main.lean).
> - [Ch26] Chojecki, P., [A note on an Erdős path problem for transcendental entire functions](https://www.ulam.ai/research/erdos514.pdf) (2026), Theorem 1.
> - [Be26] Benson, S. H., [AI-assisted Lean formalization](https://github.com/Svyable/erdos-514/tree/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72).
> - [Or26] Oriike, Y., [revised note on the fixed-comparison question](https://github.com/yuta0x89/ErdosProblems/blob/main/notes/514/erdos_514_third_question_forum_note_revised.tex).
> - [Discussion of Problem 514](https://www.erdosproblems.com/forum/thread/514), including
>   Chojecki and Sothanaphan on parts (i) and (ii), and Oriike on part (iii).

*Quoted from [FormalConjectures/ErdosProblems/514.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/514](https://www.erdosproblems.com/514).

The file states 5 research or textbook statements: 5 solved. It also has 7 test statements and 1 API statement, counted here but not shown.

## `Erdos514.erdos_514.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1).

> Let $f(z)$ be an entire transcendental function. Does there exist a path $L$ so that, for every
> $n$,
>
> $$\lvert f(z)/z^n\rvert \to \infty$$
>
> as $z\to \infty$ along $L$?
>
> Boas proved this; see [HaLi18, Problem 2.6]. It also follows from growth estimates for
> subharmonic functions applied to $\log^+ |f|$; see [LRW84] and [Wu85].
> The Lean proof [He26] assumes that $f$ is not a polynomial.
> `erdos_514.parts.i_of_not_polynomial` gives the implication to the statement below.
>
> A path is a continuous `γ : ℝ → ℂ` with $\lvert\gamma(t)\rvert\to\infty$, and "$z\to\infty$
> along $L$" means $t\to\infty$. Transcendence is `Transcendental ℂ[X] f`, as in Problem 513.

```lean
theorem erdos_514.parts.i :
    ∀ f : ℂ → ℂ, Differentiable ℂ f → Transcendental ℂ[X] f →
      ∃ γ, IsPathToInfinity γ ∧
        ∀ n : ℕ, Tendsto (fun t ↦ ‖f (γ t) / γ t ^ n‖) atTop atTop
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/514.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean#L126).

## `Erdos514.erdos_514.variants.hayman`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1).

> Hayman [Ha60] proved that there exist entire functions of infinite order, growing arbitrarily
> rapidly, such that on every path on which $f(z)\to\infty$ we have
> $\log\log\lvert f(z)\rvert = O(\log\lvert z\rvert)$, that is, $f$ has finite order on the path.
> See [HaLi18, Problem 2.6].
>
> We state the consequence that such an $f$ has infinite order. Such an $f$ is transcendental
> and has $M(r)\to\infty$, since both hold for every entire function of infinite order.
> [Be26] gives an unconditional discrete radial envelope with the same finite-order path bound;
> see [`Erdos514.CardinalPublication.radial_envelope`](https://github.com/Svyable/erdos-514/blob/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72/CardinalSolution.lean).

```lean
theorem erdos_514.variants.hayman :
    ∃ f : ℂ → ℂ, Differentiable ℂ f ∧ Transcendental ℂ[X] f ∧
      Tendsto (maxModulus f) atTop atTop ∧ IsOfInfiniteOrder f ∧
      HasFiniteOrderOnAsymptoticPaths f
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/514.lean, line 166](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean#L166).

## `Erdos514.erdos_514.parts.iii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1).

> Let $M(r)=\max_{\lvert z\rvert=r}\lvert f(z)\rvert$. Does there exist a path along which
> $\lvert f(z)\rvert$ tends to $\infty$ faster than a fixed function of $M(r)$ (such as
> $M(r)^\epsilon$)?
>
> This theorem answers the power-growth example: there is a transcendental entire function
> for which no $\epsilon>0$ and no path to infinity give the divergent quotient, even if
> $\epsilon$ may depend on $f$; see [Ha60].
> It also follows from `erdos_514.variants.hayman` by `not_exists_fast_path`.
> [Be26] gives a separate unconditional Lean proof in
> [`Erdos514.not_parts_iii`](https://github.com/Svyable/erdos-514/blob/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72/Solution.lean).
> The source also asks about a general fixed comparison. That reading is addressed by
> `erdos_514.variants.fixed_comparison`, which rules out a single divergent comparison
> $\Phi$ chosen before $f$. The two statements have different quantifier orders and neither
> asserts that every divergent comparison chosen separately for each $f$ must fail.

```lean
theorem erdos_514.parts.iii :
    ¬ ∀ f : ℂ → ℂ, Differentiable ℂ f → Transcendental ℂ[X] f →
      ∃ ε > (0 : ℝ), ∃ γ, IsPathToInfinity γ ∧
        Tendsto (fun t ↦ ‖f (γ t)‖ / maxModulus f ‖γ t‖ ^ ε) atTop atTop
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/514.lean, line 231](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean#L231).

## `Erdos514.erdos_514.variants.fixed_comparison`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000043&version=1).

> The general fixed-comparison reading of part (iii): no single divergent comparison
> function $\Phi$, chosen independently of $f$, works for every transcendental entire function.
> For each such $\Phi$, there is a transcendental entire function for which no path gives a
> divergent quotient. This follows from Hayman [Ha60]; see [Or26].
> The unconditional external proof is `Erdos514.not_exists_universal_comparison` in [Be26].

```lean
theorem erdos_514.variants.fixed_comparison :
    ¬ ∃ Φ : ℝ → ℝ, Tendsto Φ atTop atTop ∧
      ∀ f : ℂ → ℂ, Differentiable ℂ f → Transcendental ℂ[X] f →
        ∃ γ, IsPathToInfinity γ ∧
          Tendsto (fun t ↦ ‖f (γ t)‖ / Φ (maxModulus f ‖γ t‖)) atTop atTop
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/514.lean, line 245](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean#L245).

## `Erdos514.erdos_514.variants.length_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000027&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000027&version=1).

> Can the length of the path in part (i) be estimated in terms of $M(r)$?
>
> This variant bounds the full length in the disc of radius $r$ by $O(M(r)^\epsilon)$
> for each $\epsilon>0$, on one path. The full length counts repeated visits, as in
> Problem 1115. [Ch26, Theorem 1] bounds the length up to the first hit of the circle.
> The full-disc estimate follows from [Wu85, Theorem B] by applying its weighted
> arc-length estimate to $\log^+ |f|$.
>
> The registered theorem `Erdos514.LengthPublication.length_variant` proves the estimate for every
> positive constant on a single path. Taking that constant to be $1$ gives this variant.

```lean
theorem erdos_514.variants.length_bound :
    ∀ f : ℂ → ℂ, Differentiable ℂ f → Transcendental ℂ[X] f →
      ∃ γ : ℝ → ℂ, Erdos1115.IsArcLengthParam γ ∧ IsPathToInfinity γ ∧
        (∀ n : ℕ, Tendsto (fun t ↦ ‖f (γ t) / γ t ^ n‖) atTop atTop) ∧
        ∀ ε > (0 : ℝ), ∃ C > (0 : ℝ), ∀ᶠ r : ℝ in atTop,
          Erdos1115.lengthInDisc γ r ≤ ENNReal.ofReal (C * maxModulus f r ^ ε)
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/514.lean, line 265](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean#L265).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/514.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/514.lean)
- [erdosproblems.com/514](https://www.erdosproblems.com/514)
