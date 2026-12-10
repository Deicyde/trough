---
declaration: module
origin: cited
lean: WaveVectorSpace.fourierSchwartz, WaveVectorSpace.coe_fourierSchwartz, WaveVectorSpace.fourierSchwartz_apply, WaveVectorSpace.fourierSchwartzInv, WaveVectorSpace.coe_fourierSchwartzInv, WaveVectorSpace.fourierSchwartzInv_apply, WaveVectorSpace.continuous_fourierIntegral_coe_of_schwartzMap, WaveVectorSpace.continuous_fourierIntegralInv_coe_of_schwartzMap
statement: formalized
proof: formalized
---

# Fourier transforms between `𝓢(Space d, E)` and `𝓢(WaveVectorSpace d, E)`

The module `Physlib.SpaceAndTime.WaveVectorSpace.Fourier.SchwartzMap`, [Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean): 27 declarations, 5 with a docstring.

## i. Overview

> In this module are defined the Fourier transforms between the Schwartz spaces `𝓢(Space d, E)`
> and `𝓢(WaveVectorSpace d, E)`. These depend on two parameters `a : ℝ` and `b : ℝˣ` so as to agree
> with `fourierIntegral` and `fourierIntegralInv`.

## ii. Key results

> - `fourierSchwartz` : The Fourier transform on Schwartz spaces as a continuous linear map,
>   depending on two parameters `a : ℝ` and `b : ℝˣ`.
> - `fourierSchwartzInv` : The inverse Fourier transform on Schwartz spaces as a continuous
>   linear map, depending on two parameters `a : ℝ` and `b : ℝˣ`.
> - `coe_fourierSchwartz`/`coe_fourierSchwartzInv` : The Fourier transform of a Schwartz map
>   agrees with the Fourier integral of its coercion to a function, and similarly for the inverse
>   Fourier transform. In particular, the parametrizations in terms of `a` and `b` are the same.
> - `fourierSchwartzInv_fourierSchwartz_eq`/`fourierSchwartz_fourierSchwartzInv_eq` :
>   The Fourier inversion formulae for `fourierSchwartz` and `fourierSchwartzInv`.
> - `fourierSchwartzEquiv` : The Fourier transform and its inverse between the Schwartz spaces
>   `𝓢(Space d, E)` and `𝓢(WaveVectorSpace d, E)` bundled as a continuous linear equivalence
>   when `E` is a complete space.
> - `norm_fourierSchwartz_toL2_eq`/`norm_fourierSchwartzInv_toL2_eq` : Parseval's identity
>   for `fourierSchwartz` and `fourierSchwartzInv`, expressed in terms of the L2 norm.

## iv. References

## A. Fourier transforms

### A.1. As continuous linear maps

**`WaveVectorSpace.fourierSchwartz`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L77).

> The Fourier transform between Schwartz spaces as a continuous linear map.

```lean
def fourierSchwartz : 𝓢(Space d, E) →L[𝕜] 𝓢(WaveVectorSpace d, E)
```

**`WaveVectorSpace.coe_fourierSchwartz`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L84).

```lean
lemma coe_fourierSchwartz : fourierSchwartz a b 𝕜 f = fourierIntegral a b f
```

**`WaveVectorSpace.fourierSchwartz_apply`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L88).

```lean
lemma fourierSchwartz_apply : fourierSchwartz a b 𝕜 f k = fourierIntegral a b f k
```

**`WaveVectorSpace.fourierSchwartzInv`**, a def, [line 92](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L92).

> The inverse Fourier transform between Schwartz spaces as a continuous linear map.

```lean
def fourierSchwartzInv : 𝓢(WaveVectorSpace d, E) →L[𝕜] 𝓢(Space d, E)
```

**`WaveVectorSpace.coe_fourierSchwartzInv`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L100).

```lean
lemma coe_fourierSchwartzInv : fourierSchwartzInv a b 𝕜 g = fourierIntegralInv a b g
```

**`WaveVectorSpace.fourierSchwartzInv_apply`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L104).

```lean
lemma fourierSchwartzInv_apply : fourierSchwartzInv a b 𝕜 g x = fourierIntegralInv a b g x
```

### A.2. Basic properties

> Basic properties about (inverse) Fourier integrals of Schwartz maps
> can be inferred from `coe_fourierSchwartz` and `coe_fourierTransfromInvCLM`.

**`WaveVectorSpace.continuous_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L119).

```lean
lemma continuous_fourierIntegral_coe_of_schwartzMap : Continuous (fourierIntegral a b f)
```

**`WaveVectorSpace.continuous_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L123).

```lean
lemma continuous_fourierIntegralInv_coe_of_schwartzMap : Continuous (fourierIntegralInv a b g)
```

**`WaveVectorSpace.differentiable_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L127).

```lean
lemma differentiable_fourierIntegral_coe_of_schwartzMap :
    Differentiable ℝ (fourierIntegral a b f)
```

**`WaveVectorSpace.differentiable_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L132).

```lean
lemma differentiable_fourierIntegralInv_coe_of_schwartzMap :
    Differentiable ℝ (fourierIntegralInv a b g)
```

**`WaveVectorSpace.smooth_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L137).

```lean
lemma smooth_fourierIntegral_coe_of_schwartzMap (n : ℕ∞) : ContDiff ℝ n (fourierIntegral a b f)
```

**`WaveVectorSpace.smooth_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L141).

```lean
lemma smooth_fourierIntegralInv_coe_of_schwartzMap (n : ℕ∞) :
    ContDiff ℝ n (fourierIntegralInv a b g)
```

**`WaveVectorSpace.integrable_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L146).

```lean
lemma integrable_fourierIntegral_coe_of_schwartzMap : Integrable (fourierIntegral a b f)
```

**`WaveVectorSpace.integrable_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L150).

```lean
lemma integrable_fourierIntegralInv_coe_of_schwartzMap : Integrable (fourierIntegralInv a b g)
```

**`WaveVectorSpace.integrable_pow_mul_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L154).

```lean
lemma integrable_pow_mul_fourierIntegral_coe_of_schwartzMap (n : ℕ) :
    Integrable (fun k ↦ ‖k‖ ^ n * ‖fourierIntegral a b f k‖)
```

**`WaveVectorSpace.integrable_pow_mul_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L159).

```lean
lemma integrable_pow_mul_fourierIntegralInv_coe_of_schwartzMap (n : ℕ) :
    Integrable (fun x ↦ ‖x‖ ^ n * ‖fourierIntegralInv a b g x‖)
```

### A.3. Inversion

**`WaveVectorSpace.fourierSchwartzInv_fourierSchwartz_eq`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L171).

> The Fourier inversion formula: `𝓕⁻ (𝓕 f) = f` for `f : 𝓢(Space d, E)`.

```lean
lemma fourierSchwartzInv_fourierSchwartz_eq [CompleteSpace E] :
    fourierSchwartzInv a b 𝕜 (fourierSchwartz a b 𝕜 f) = f
```

**`WaveVectorSpace.fourierSchwartz_fourierSchwartzInv_eq`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L179).

> The Fourier inversion formula: `𝓕 (𝓕⁻ g) = g` for `g : 𝓢(WaveVectorSpace d, E)`.

```lean
lemma fourierSchwartz_fourierSchwartzInv_eq [CompleteSpace E] :
    fourierSchwartz a b 𝕜 (fourierSchwartzInv a b 𝕜 g) = g
```

### A.4. As a continuous linear equivalence

**`WaveVectorSpace.fourierSchwartzEquiv`**, a def, [line 194](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L194).

> The Fourier transform between Schwartz spaces as a continuous linear equivalence.

```lean
def fourierSchwartzEquiv : 𝓢(Space d, E) ≃L[𝕜] 𝓢(WaveVectorSpace d, E)
```

**`WaveVectorSpace.fourierSchwartzEquiv_apply`**, a lemma, [line 197](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L197).

```lean
lemma fourierSchwartzEquiv_apply : fourierSchwartzEquiv a b 𝕜 f = fourierSchwartz a b 𝕜 f
```

**`WaveVectorSpace.fourierSchwartzEquiv_symm_apply`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L199).

```lean
lemma fourierSchwartzEquiv_symm_apply :
    (fourierSchwartzEquiv a b 𝕜).symm g = fourierSchwartzInv a b 𝕜 g
```

## B. Integration

**`WaveVectorSpace.integral_inner_fourierSchwartz_fourierSchwartz`**, a lemma, [line 215](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L215).

```lean
lemma integral_inner_fourierSchwartz_fourierSchwartz :
    ∫ k, ⟪fourierSchwartz a b ℂ f₁ k, fourierSchwartz a b ℂ f₂ k⟫_ℂ
      = (2 * π) ^ (a * d) • ∫ x, ⟪f₁ x, f₂ x⟫_ℂ
```

**`WaveVectorSpace.integral_inner_fourierSchwartzInv_fourierSchwartzInv`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L223).

```lean
lemma integral_inner_fourierSchwartzInv_fourierSchwartzInv :
    ∫ x, ⟪fourierSchwartzInv a b ℂ g₁ x, fourierSchwartzInv a b ℂ g₂ x⟫_ℂ
      = (2 * π) ^ (-a * d) • ∫ k, ⟪g₁ k, g₂ k⟫_ℂ
```

## C. ToL2

**`WaveVectorSpace.inner_fourierSchwartz_toL2_eq`**, a lemma, [line 234](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L234).

```lean
lemma inner_fourierSchwartz_toL2_eq :
    ⟪(fourierSchwartz a b ℂ f₁).toLp 2, (fourierSchwartz a b ℂ f₂).toLp 2⟫_ℂ
      = (2 * π) ^ (a * d) • ⟪f₁.toLp 2, f₂.toLp 2⟫_ℂ
```

**`WaveVectorSpace.inner_fourierSchwartzInv_toL2_eq`**, a lemma, [line 239](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L239).

```lean
lemma inner_fourierSchwartzInv_toL2_eq :
    ⟪(fourierSchwartzInv a b ℂ g₁).toLp 2, (fourierSchwartzInv a b ℂ g₂).toLp 2⟫_ℂ
      = (2 * π) ^ (-a * d) • ⟪g₁.toLp 2, g₂.toLp 2⟫_ℂ
```

**`WaveVectorSpace.norm_fourierSchwartz_toL2_eq`**, a lemma, [line 245](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L245).

```lean
lemma norm_fourierSchwartz_toL2_eq :
    ‖(fourierSchwartz a b ℂ f₁).toLp 2‖ = (2 * π) ^ (a * d / 2) * ‖f₁.toLp 2‖
```

**`WaveVectorSpace.norm_fourierSchwartzInv_toL2_eq`**, a lemma, [line 252](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L252).

```lean
lemma norm_fourierSchwartzInv_toL2_eq :
    ‖(fourierSchwartzInv a b ℂ g₁).toLp 2‖ = (2 * π) ^ (-a * d / 2) * ‖g₁.toLp 2‖
```

## Depends on

- [Fourier transforms between `Space` and `WaveVectorSpace`](fourier-basic.md)

## Sources

- [Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean)
