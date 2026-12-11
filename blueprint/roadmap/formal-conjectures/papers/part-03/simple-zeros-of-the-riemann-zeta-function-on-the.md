---
declaration: theorem
origin: cited
lean: riemannZeta.simple_prop_two_thirds, riemannZeta.distinct_prop_five_sixths, riemannZeta.simple_prop_montgomeryTaylor, riemannZeta.distinct_prop_montgomeryTaylor, riemannZeta.simple_prop_lt, riemannZeta.simple_prop_one_hundred, riemannZeta.distinct_prop_lt, riemannZeta.distinct_prop_one_hundred, DirichletCharacter.simple_prop_two_thirds, DirichletCharacter.distinct_prop_five_sixths, DirichletCharacter.simple_prop_montgomeryTaylor, DirichletCharacter.distinct_prop_montgomeryTaylor, DirichletCharacter.simple_prop_lt, DirichletCharacter.simple_prop_one_hundred, DirichletCharacter.distinct_prop_lt, DirichletCharacter.distinct_prop_one_hundred
statement: formalized
---

# Simple zeros of the Riemann zeta function on the critical line

> *References:*
> - [Cl26] Claude (Anthropic), *More than two thirds of the zeros of the Riemann zeta function are
>   simple and on the critical line*, August 2026.
>   [pdf](https://www-cdn.anthropic.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf),
>   [Lean formalisation](https://github.com/anthropics/zeta-23-lean).
> - [BH13] Bui, H. M. and Heath-Brown, D. R., *On simple zeros of the Riemann zeta-function*, 2013.
>   [arXiv:1302.5018](https://arxiv.org/abs/1302.5018)
> - [Kn26] K. M. Knausgård, [dyadic lower bound for distinct critical-line zeros](https://github.com/josusanmartin/riemann/blob/d4d280813d0b4f2a8fbb89229755b24f1dfee63e/submissions/knausgard-rh-reflected-kernel-8542/submission.json),
>   with the [compact RH kernel replay](https://github.com/josusanmartin/riemann/releases/tag/compact-rh-854225-v1).
> - [Wikipedia](https://en.wikipedia.org/wiki/Riemann_hypothesis#Zeros_on_the_critical_line)
>
> For a nontrivial zero `ρ = β + iγ` of `ζ` (or of a Dirichlet `L`-function) with multiplicity
> `m_ρ`, and `0 ≤ T₁ < T₂`, write
> - `N(T₁, T₂) = ∑_{T₁ < γ ≤ T₂} m_ρ` for the zeros counted with multiplicity,
> - `N_d(T₁, T₂) = #{ρ : T₁ < γ ≤ T₂}` for the distinct zeros, and
> - `Ns(T₁, T₂) = #{ρ : T₁ < γ ≤ T₂, β = 1/2, m_ρ = 1}` for the simple zeros on the critical line.
>
> [Cl26, Theorem A] proves unconditionally that `Ns(T, 2T) ≥ (2/3 - o(1)) N(T, 2T)` and
> `N_d(T, 2T) ≥ (5/6 - o(1)) N(T, 2T)`, improving to `2 - c_MT⁻¹ = 0.6725…` and
> `(3 - c_MT⁻¹) / 2 = 0.8362…` with the Montgomery–Taylor window, where
> `c_MT⁻¹ = 1/2 + cot(1/√2)/√2`; [Cl26, Theorem B] is the same for `L(s, χ)`, `χ` primitive.

*Quoted from [FormalConjectures/Paper/RiemannZetaZeros.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 16 research or textbook statements: 6 open and 10 solved.

## `riemannZeta.simple_prop_two_thirds`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/FinalMult.lean#L350](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/FinalMult.lean#L350).

> At least two thirds of the nontrivial zeros of `ζ`, counted with
> multiplicity, are simple and on the critical line [Cl26, Theorem A (i)].

```lean
theorem simple_prop_two_thirds : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (2 / 3 - o T) * N riemannZeta T (2 * T) ≤ Ns riemannZeta T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L86).

## `riemannZeta.distinct_prop_five_sixths`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/FinalMult.lean#L358](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/FinalMult.lean#L358).

> At least five sixths of the nontrivial zeros of `ζ`, counted with
> multiplicity, are distinct [Cl26, Theorem A (ii)].

```lean
theorem distinct_prop_five_sixths : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (5 / 6 - o T) * N riemannZeta T (2 * T) ≤ Nd riemannZeta T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L95).

## `riemannZeta.simple_prop_montgomeryTaylor`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmD/Mult.lean#L435](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmD/Mult.lean#L435).

> The proportion of simple zeros of `ζ` on the critical line is at least
> `2 - c_MT⁻¹ = 0.6725…`. [Cl26, Theorem A]

```lean
theorem simple_prop_montgomeryTaylor : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (2 - montgomeryTaylorConst⁻¹ - o T) * N riemannZeta T (2 * T) ≤
      Ns riemannZeta T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L104).

## `riemannZeta.distinct_prop_montgomeryTaylor`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmD/Mult.lean#L449](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmD/Mult.lean#L449).

> The proportion of distinct zeros of `ζ` is at least `(3 - c_MT⁻¹) / 2 = 0.8362…`,
> [Cl26, Theorem A].

```lean
theorem distinct_prop_montgomeryTaylor : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, ((3 - montgomeryTaylorConst⁻¹) / 2 - o T) * N riemannZeta T (2 * T) ≤
      Nd riemannZeta T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L114).

## `riemannZeta.simple_prop_lt`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-25-000005](https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-25-000005).

> The proportion of simple zeros of `ζ` on the critical line exceeds the Montgomery–Taylor
> bound $H = 2 - c_{\mathrm{MT}}^{-1}$ by a fixed positive amount.
> [Lince’s three-point estimate](https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-25-000005)
> gives the unconditional asymptotic lower bound $(149000000 H - 99200)/148800133$ on $(T,2T]$.
> The [Lean derivation](https://github.com/DomTheDeveloper/ProofPlaygrond/blob/0306ab722d6e99db486fd84250a06aabd145592e/SimplePropLt.lean#L95) uses the same dyadic window for both counts.
>
> Assuming the Riemann Hypothesis, Bui and Heath-Brown [BH13] proved that the proportion of simple
> zeros is at least `19/27 = 0.7037…`. They count the zeros with `0 < γ < T`, and the statement here
> counts those with `T < γ ≤ 2T`.

```lean
theorem simple_prop_lt : ∃ c > 2 - montgomeryTaylorConst⁻¹, ∃ o : ℝ → ℝ,
    o =o[atTop] (1 : ℝ → ℝ) ∧
      ∀ T > 0, (c - o T) * N riemannZeta T (2 * T) ≤ Ns riemannZeta T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L130).

## `riemannZeta.simple_prop_one_hundred`

Open: stated without proof.

> Almost all nontrivial zeros of `ζ` are simple and on the critical line.

```lean
theorem simple_prop_one_hundred : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (1 - o T) * N riemannZeta T (2 * T) ≤ Ns riemannZeta T (2 * T)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L137).

## `riemannZeta.distinct_prop_lt`

Solved: stated here; a Lean proof is at [https://github.com/DomTheDeveloper/formal-conjectures/blob/f951bc57ee15d1a0c3f970a4bdd64a76e3c9d8f9/Proofs/DistinctZeros/Result.lean#L14-L21](https://github.com/DomTheDeveloper/formal-conjectures/blob/f951bc57ee15d1a0c3f970a4bdd64a76e3c9d8f9/Proofs/DistinctZeros/Result.lean#L14-L21).

> The proportion of distinct zeros of `ζ` in `(T, 2T]` exceeds the Montgomery–Taylor bound
> `(3 - c_MT⁻¹) / 2 = 0.8362…`. The witness `c = 17/20` follows from Knausgård's dyadic
> `0.854225 - o(1)` estimate [Kn26] for distinct critical-line zeros counted against all zeros
> with multiplicity. Bui and Heath-Brown [BH13] give a cumulative bound of `0.84665` under RH.

```lean
theorem distinct_prop_lt : ∃ c > (3 - montgomeryTaylorConst⁻¹) / 2, ∃ o : ℝ → ℝ,
    o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (c - o T) * N riemannZeta T (2 * T) ≤ Nd riemannZeta T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 147](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L147).

## `riemannZeta.distinct_prop_one_hundred`

Open: stated without proof.

> Almost all nontrivial zeros of `ζ` are simple.

```lean
theorem distinct_prop_one_hundred : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (1 - o T) * N riemannZeta T (2 * T) ≤ Nd riemannZeta T (2 * T)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 154](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L154).

## `DirichletCharacter.simple_prop_two_thirds`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmE/Mult.lean#L324](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmE/Mult.lean#L324).

> At least two thirds of the nontrivial zeros of `L(s, χ)`, `χ` primitive,
> counted with multiplicity, are simple and on the critical line, [Cl26, Theorem B].

```lean
theorem simple_prop_two_thirds (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (2 / 3 - o T) * N (LFunction χ) T (2 * T) ≤ Ns (LFunction χ) T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 169](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L169).

## `DirichletCharacter.distinct_prop_five_sixths`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmE/Mult.lean#L333](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmE/Mult.lean#L333).

> At least five sixths of the nontrivial zeros of `L(s, χ)`, `χ` primitive,
> counted with multiplicity, are distinct, [Cl26, Theorem B].

```lean
theorem distinct_prop_five_sixths (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (5 / 6 - o T) * N (LFunction χ) T (2 * T) ≤ Nd (LFunction χ) T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 178](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L178).

## `DirichletCharacter.simple_prop_montgomeryTaylor`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmDE/Mult.lean#L429](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmDE/Mult.lean#L429).

> The proportion of simple zeros of `L(s, χ)`, `χ` primitive, on the critical line is at
> least `2 - c_MT⁻¹ = 0.6725…`, [Cl26, Theorem B].

```lean
theorem simple_prop_montgomeryTaylor (hχ : χ.IsPrimitive) :
    ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (2 - montgomeryTaylorConst⁻¹ - o T) * N (LFunction χ) T (2 * T) ≤
      Ns (LFunction χ) T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 187](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L187).

## `DirichletCharacter.distinct_prop_montgomeryTaylor`

Solved: stated here; a Lean proof is at [https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmDE/Mult.lean#L437](https://github.com/anthropics/zeta-23-lean/blob/v1.0/Zeta23/ThmDE/Mult.lean#L437).

> The proportion of distinct zeros of `L(s, χ)`, `χ` primitive, is at least
> `(3 - c_MT⁻¹) / 2 = 0.8362…`, [Cl26, Theorem B].

```lean
theorem distinct_prop_montgomeryTaylor (hχ : χ.IsPrimitive) :
    ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, ((3 - montgomeryTaylorConst⁻¹) / 2 - o T) * N (LFunction χ) T (2 * T) ≤
      Nd (LFunction χ) T (2 * T)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 198](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L198).

## `DirichletCharacter.simple_prop_lt`

Open: stated without proof.

> Is the proportion of simple zeros of `L(s, χ)`, `χ` primitive, on the critical line
> unconditionally larger than the Montgomery–Taylor bound `2 - c_MT⁻¹ = 0.6725…`?

```lean
theorem simple_prop_lt (hχ : χ.IsPrimitive) : ∃ c > 2 - montgomeryTaylorConst⁻¹, ∃ o : ℝ → ℝ,
    o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (c - o T) * N (LFunction χ) T (2 * T) ≤ Ns (LFunction χ) T (2 * T)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 207](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L207).

## `DirichletCharacter.simple_prop_one_hundred`

Open: stated without proof.

> Almost all nontrivial zeros of `L(s, χ)`, `χ` primitive, are simple and on the critical
> line.

```lean
theorem simple_prop_one_hundred (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (1 - o T) * N (LFunction χ) T (2 * T) ≤ Ns (LFunction χ) T (2 * T)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 215](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L215).

## `DirichletCharacter.distinct_prop_lt`

Open: stated without proof.

> Is the proportion of distinct zeros of `L(s, χ)`, `χ` primitive, unconditionally larger than
> the Montgomery–Taylor bound `(3 - c_MT⁻¹) / 2 = 0.8362…`?

```lean
theorem distinct_prop_lt (hχ : χ.IsPrimitive) : ∃ c > (3 - montgomeryTaylorConst⁻¹) / 2,
    ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
      ∀ T > 0, (c - o T) * N (LFunction χ) T (2 * T) ≤ Nd (LFunction χ) T (2 * T)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 222](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L222).

## `DirichletCharacter.distinct_prop_one_hundred`

Open: stated without proof.

> Almost all nontrivial zeros of `L(s, χ)`, `χ` primitive, are simple.

```lean
theorem distinct_prop_one_hundred (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (1 - o T) * N (LFunction χ) T (2 * T) ≤ Nd (LFunction χ) T (2 * T)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/RiemannZetaZeros.lean, line 229](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean#L229).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/RiemannZetaZeros.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/RiemannZetaZeros.lean)
- [pdf](https://www-cdn.anthropic.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)
