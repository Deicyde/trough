---
declaration: theorem
origin: cited
lean: Erdos1118.erdos_1118.parts.i, Erdos1118.erdos_1118.variants.best_possible, Erdos1118.erdos_1118.parts.ii, Erdos1118.erdos_1118.variants.goldberg_example
statement: formalized
---

# Erdős Problem 1118

> *References:*
> - [erdosproblems.com/1118](https://www.erdosproblems.com/1118)
> - [Ha74] Hayman, W. K., *Research problems in function theory: new problems*. Proceedings of
>   the Symposium on Complex Analysis (Canterbury, 1973), London Math. Soc. Lecture Note Ser. 12
>   (1974), 155--180.
> - [HaLi18] Hayman, W. K. and Lingham, E. F., *Research problems in function theory*.
>   [arXiv:1809.07200](https://arxiv.org/abs/1809.07200) (2018).
> - [Ha77] Hansen, L. J., *On the growth of entire functions bounded on large sets*.
>   Canad. J. Math. 29 (1977), 1287--1291.
> - [Ca77] Camera, G., *On the minimum rate of growth of certain classes of integral and subharmonic
>   functions*. PhD thesis, Imperial College, University of London (1977).
> - [Go79b] Gol'dberg, A. A., *Sets on which the modulus of an entire function has a lower bound*.
>   Sibirsk. Mat. Zh. 20 (1979), 512--518, 691.

*Quoted from [FormalConjectures/ErdosProblems/1118.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1118.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1118](https://www.erdosproblems.com/1118).

The file states 4 research or textbook statements: 4 solved. It also has 1 test statement and 1 API statement, counted here but not shown.

## `Erdos1118.erdos_1118.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000019](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000019).

> Let $f(z)$ be a non-constant entire function such that, for some $c$, the set
> $E(c)=\{ z: \lvert f(z)\rvert >c\}$ has finite measure.
> What is the minimum growth rate of $f(z)$?
>
> This is Problem 2.40 in [Ha74], where it is attributed to Erdős. Hayman conjectured that
>
> $$\int_0^\infty \frac{r}{\log\log M(r)}\,\mathrm{d}r\lt \infty,$$
>
> where $M(r)=\max_{\lvert z\rvert=r}\lvert f(z)\rvert$. This was proved by Camera [Ca77] and by
> Gol'dberg [Go79b], see [HaLi18, Update 2.40]. Hansen [Ha77, p. 1287] also states it. We state
> this necessary condition; `erdos_1118.variants.best_possible` shows that it cannot be improved, and
> the two together answer the question.
>
> Since $f$ is non-constant, $M(r)\to\infty$ and the integrand is positive for large $r$. We read
> the integral as a condition at infinity: integrability on $(R,\infty)$ for some $R$.

```lean
theorem erdos_1118.parts.i (f : ℂ → ℂ) (hf : Differentiable ℂ f)
    (hnc : ¬ ∃ a : ℂ, ∀ z, f z = a) (c : ℝ) (hc : volume (superlevelSet f c) < ⊤) :
    ∃ R : ℝ, IntegrableOn (fun r : ℝ ↦ r / Real.log (Real.log (maxModulus f r))) (Set.Ioi R)
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1118.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1118.lean#L85).

## `Erdos1118.erdos_1118.variants.best_possible`

Solved: stated here without proof.

> Camera [Ca77] also showed that this is best possible, in the following form (see the reading
> below): if $\varphi$ is increasing and
> $\int^\infty r\,\mathrm{d}r/\varphi(r)\lt \infty$, then there is an entire function $f$ with
> $\log\log M(r,f)\lt \varphi(r)$ which is bounded outside a set of finite area
> [HaLi18, Update 2.40].
>
> [HaLi18] prints the hypothesis as $\int r\,\mathrm{d}r/\varphi(r)=\infty$. This contradicts the
> necessity of the integral condition in `erdos_1118.parts.i`, so we read it as convergence. We also
> take $f$ non-constant, $\varphi$ positive for large $r$, and the bound for large $r$.

```lean
theorem erdos_1118.variants.best_possible (φ : ℝ → ℝ) (hφ : Monotone φ)
    (hpos : ∀ᶠ r in atTop, 0 < φ r)
    (hint : ∃ R : ℝ, IntegrableOn (fun r : ℝ ↦ r / φ r) (Set.Ioi R)) :
    ∃ f : ℂ → ℂ, Differentiable ℂ f ∧ (¬ ∃ a : ℂ, ∀ z, f z = a) ∧
      (∃ c : ℝ, volume (superlevelSet f c) < ⊤) ∧
      ∀ᶠ r in atTop, Real.log (Real.log (maxModulus f r)) < φ r
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1118.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1118.lean#L102).

## `Erdos1118.erdos_1118.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000019](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000019).

> If $E(c)$ has finite measure then must there exist $c'\lt c$ such that $E(c')$ has finite measure?
>
> The answer is no, by Gol'dberg [Go79b]. He showed that the set
> $T=\{c>0 : \lvert E(c)\rvert\lt \infty\}$ can be any of $\emptyset$, $(0,\infty)$, $[m,\infty)$ and
> $(m,\infty)$ with $0\lt m\lt \infty$ (see the zbMATH review Zbl 0416.30024); the case $T=[m,\infty)$
> gives the answer. For $c\le 0$ the set $E(c)$ always has infinite measure, so only $c'>0$
> matters.

```lean
theorem erdos_1118.parts.ii :
    ¬ ∀ f : ℂ → ℂ, Differentiable ℂ f → (¬ ∃ a : ℂ, ∀ z, f z = a) →
      ∀ c : ℝ, volume (superlevelSet f c) < ⊤ → ∃ c' < c, volume (superlevelSet f c') < ⊤
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1118.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1118.lean#L121).

## `Erdos1118.erdos_1118.variants.goldberg_example`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000019](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000019).

> Gol'dberg [Go79b] gave an entire function $f$ for which the area $A(c)$ of $E(c)$ is finite for
> some $c$ but not for all $c$ [HaLi18, Update 2.40]. We take $c>0$, since for $c\le 0$ the set
> $E(c)$ always has infinite measure.

```lean
theorem erdos_1118.variants.goldberg_example :
    ∃ f : ℂ → ℂ, Differentiable ℂ f ∧ (¬ ∃ a : ℂ, ∀ z, f z = a) ∧
      (∃ c : ℝ, 0 < c ∧ volume (superlevelSet f c) < ⊤) ∧
      ∃ c : ℝ, 0 < c ∧ volume (superlevelSet f c) = ⊤
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1118.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1118.lean#L133).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1118.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1118.lean)
- [erdosproblems.com/1118](https://www.erdosproblems.com/1118)
