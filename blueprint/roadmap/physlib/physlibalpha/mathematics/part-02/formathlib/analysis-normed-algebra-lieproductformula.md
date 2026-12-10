---
declaration: module
origin: cited
lean: NormedSpace.norm_exp_le_exp_norm, NormedSpace.norm_pow_sub_pow_le, NormedSpace.tendsto_pow_of_tendsto_nat_smul_sub_exp, NormedSpace.tendsto_nat_smul_exp_mul_exp_sub_exp, NormedSpace.tendsto_exp_mul_exp_pow, NormedSpace.tendsto_pow_of_hasDerivAt
statement: formalized
proof: formalized
---

# The Lie product formula

The module `PhyslibAlpha.Mathematics.ForMathlib.Analysis.Normed.Algebra.LieProductFormula`, [PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean): 6 declarations, 6 with a docstring.

> The exponential of a sum as a limit of products of exponentials.

## i. Overview

> In a complete normed algebra over `ℝ` with `‖1‖ = 1`,
> `(exp (X / n) exp (Y / n)) ^ n → exp (X + Y)` as `n → ∞`. This is the Lie product formula,
> known in physics as the Trotter product formula. It is what makes the generators of the
> one-parameter subgroups of a closed group of matrices closed under addition. Likewise, for a
> curve `γ` with `γ 0 = 1` and derivative `X` at `0`, `γ (t / n) ^ n → exp (t X)`, which places
> the derivative of a curve in a closed group of matrices in its Lie algebra.
>
> Both proofs compare a sequence `a` with `b = exp (Z / n)`, whose `n`-th power is `exp Z`. For
> large `n` both have norm at most `M = exp ((‖Z‖ + 1) / n)`, so telescoping gives
> `‖a ^ n − b ^ n‖ ≤ n M ^ n ‖a − b‖`, with `M ^ n = exp (‖Z‖ + 1)`. For
> `a = exp (X / n) exp (Y / n)` and `Z = X + Y`, the two curves `t ↦ exp (t X) exp (t Y)` and
> `t ↦ exp (t (X + Y))` agree at `t = 0` together with their derivatives, so `‖a − b‖` is small
> compared with `1 / n`, and `n ‖a − b‖ → 0`. The same holds for `a = γ (t / n)` and `Z = t X`.

## ii. Key results

> - `NormedSpace.norm_exp_le_exp_norm` : `‖exp x‖ ≤ exp ‖x‖`.
> - `NormedSpace.norm_pow_sub_pow_le` : `‖a ^ n − b ^ n‖ ≤ n M ^ n ‖a − b‖` when `‖a‖, ‖b‖ ≤ M`
>   and `1 ≤ M`.
> - `NormedSpace.tendsto_pow_of_tendsto_nat_smul_sub_exp` : `a n ^ n → exp Z` when
>   `n (a n − exp (Z / n)) → 0`.
> - `NormedSpace.tendsto_exp_mul_exp_pow` : the Lie product formula.
> - `NormedSpace.tendsto_pow_of_hasDerivAt` : `γ (t / n) ^ n → exp (t X)` for a curve `γ` through
>   `1` with derivative `X`.

## iv. References

> * B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer (2015).

## A. Norm bounds

**`NormedSpace.norm_exp_le_exp_norm`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean#L74).

> The exponential is bounded by the real exponential of the norm, term by term in the
> exponential series.

```lean
lemma norm_exp_le_exp_norm (x : 𝔸) : ‖exp x‖ ≤ Real.exp ‖x‖
```

**`NormedSpace.norm_pow_sub_pow_le`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean#L85).

> The difference of two `n`-th powers, by telescoping:
> `‖a ^ n − b ^ n‖ ≤ n M ^ n ‖a − b‖` when `‖a‖, ‖b‖ ≤ M` and `1 ≤ M`.

```lean
lemma norm_pow_sub_pow_le {a b : 𝔸} {M : ℝ} (hM : 1 ≤ M) (ha : ‖a‖ ≤ M) (hb : ‖b‖ ≤ M)
    (n : ℕ) : ‖a ^ n - b ^ n‖ ≤ n * M ^ n * ‖a - b‖
```

## B. Powers approximating the exponential

**`NormedSpace.tendsto_pow_of_tendsto_nat_smul_sub_exp`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean#L113).

> If `a n` agrees with `exp (Z / n)` up to an error small compared with `1 / n`, then
> `a n ^ n → exp Z`. The powers are compared by telescoping, `norm_pow_sub_pow_le`, with both
> `a n` and `exp (Z / n)` bounded by `exp ((‖Z‖ + 1) / n)` for large `n`.

```lean
lemma tendsto_pow_of_tendsto_nat_smul_sub_exp {a : ℕ → 𝔸} {Z : 𝔸}
    (h : Tendsto (fun n : ℕ => (n : ℝ) • (a n - exp ((n : ℝ)⁻¹ • Z))) atTop (𝓝 0)) :
    Tendsto (fun n : ℕ => a n ^ n) atTop (𝓝 (exp Z))
```

## C. The Lie product formula

**`NormedSpace.tendsto_nat_smul_exp_mul_exp_sub_exp`**, a lemma, [line 173](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean#L173).

> The curves `t ↦ exp (t X) exp (t Y)` and `t ↦ exp (t (X + Y))` agree to first order at
> `t = 0`: `n (exp (X / n) exp (Y / n) − exp ((X + Y) / n)) → 0`.

```lean
lemma tendsto_nat_smul_exp_mul_exp_sub_exp (X Y : 𝔸) :
    Tendsto (fun n : ℕ => (n : ℝ) • (exp ((n : ℝ)⁻¹ • X) * exp ((n : ℝ)⁻¹ • Y) -
      exp ((n : ℝ)⁻¹ • (X + Y)))) atTop (𝓝 0)
```

**`NormedSpace.tendsto_exp_mul_exp_pow`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean#L190).

> **The Lie product formula**: `(exp (X / n) exp (Y / n)) ^ n → exp (X + Y)`.

```lean
lemma tendsto_exp_mul_exp_pow (X Y : 𝔸) :
    Tendsto (fun n : ℕ => (exp ((n : ℝ)⁻¹ • X) * exp ((n : ℝ)⁻¹ • Y)) ^ n) atTop
      (𝓝 (exp (X + Y)))
```

## D. Powers along a curve

**`NormedSpace.tendsto_pow_of_hasDerivAt`**, a lemma, [line 203](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean#L203).

> For a curve `γ` with `γ 0 = 1` and derivative `X` at `0`, `γ (t / n) ^ n → exp (t X)`.
> The curves `s ↦ γ (s t)` and `s ↦ exp (s t X)` agree to first order at `s = 0`.

```lean
lemma tendsto_pow_of_hasDerivAt {γ : ℝ → 𝔸} {X : 𝔸} (h1 : γ 0 = 1) (hγ : HasDerivAt γ X 0)
    (t : ℝ) : Tendsto (fun n : ℕ => γ ((n : ℝ)⁻¹ * t) ^ n) atTop (𝓝 (exp (t • X)))
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/LieProductFormula.lean)
