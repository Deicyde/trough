---
declaration: module
origin: cited
lean: WaveVectorSpace.fourierSchwartz, WaveVectorSpace.coe_fourierSchwartz, WaveVectorSpace.fourierSchwartz_apply, WaveVectorSpace.fourierSchwartzInv, WaveVectorSpace.coe_fourierSchwartzInv, WaveVectorSpace.fourierSchwartzInv_apply, WaveVectorSpace.continuous_fourierIntegral_coe_of_schwartzMap, WaveVectorSpace.continuous_fourierIntegralInv_coe_of_schwartzMap
statement: formalized
proof: formalized
---

# Fourier transforms between `𝓢(Space d, E)` and `𝓢(WaveVectorSpace d, E)`

The module `Physlib.SpaceAndTime.WaveVectorSpace.Fourier.SchwartzMap`, [Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean): 21 declarations, 5 with a docstring.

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

## iv. References

## A. Fourier transforms

### A.1. As continuous linear maps

**`WaveVectorSpace.fourierSchwartz`**, a def, [line 73](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L73).

> The Fourier transform between Schwartz spaces as a continuous linear map.

```lean
def fourierSchwartz : 𝓢(Space d, E) →L[𝕜] 𝓢(WaveVectorSpace d, E)
```

**`WaveVectorSpace.coe_fourierSchwartz`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L80).

```lean
lemma coe_fourierSchwartz : fourierSchwartz a b 𝕜 f = fourierIntegral a b f
```

**`WaveVectorSpace.fourierSchwartz_apply`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L84).

```lean
lemma fourierSchwartz_apply : fourierSchwartz a b 𝕜 f k = fourierIntegral a b f k
```

**`WaveVectorSpace.fourierSchwartzInv`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L88).

> The inverse Fourier transform between Schwartz spaces as a continuous linear map.

```lean
def fourierSchwartzInv : 𝓢(WaveVectorSpace d, E) →L[𝕜] 𝓢(Space d, E)
```

**`WaveVectorSpace.coe_fourierSchwartzInv`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L96).

```lean
lemma coe_fourierSchwartzInv : fourierSchwartzInv a b 𝕜 g = fourierIntegralInv a b g
```

**`WaveVectorSpace.fourierSchwartzInv_apply`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L100).

```lean
lemma fourierSchwartzInv_apply : fourierSchwartzInv a b 𝕜 g x = fourierIntegralInv a b g x
```

### A.2. Basic properties

> Basic properties about (inverse) Fourier integrals of Schwartz maps
> can be inferred from `coe_fourierSchwartz` and `coe_fourierTransfromInvCLM`.

**`WaveVectorSpace.continuous_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L115).

```lean
lemma continuous_fourierIntegral_coe_of_schwartzMap : Continuous (fourierIntegral a b f)
```

**`WaveVectorSpace.continuous_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L119).

```lean
lemma continuous_fourierIntegralInv_coe_of_schwartzMap : Continuous (fourierIntegralInv a b g)
```

**`WaveVectorSpace.differentiable_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L123).

```lean
lemma differentiable_fourierIntegral_coe_of_schwartzMap :
    Differentiable ℝ (fourierIntegral a b f)
```

**`WaveVectorSpace.differentiable_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L128).

```lean
lemma differentiable_fourierIntegralInv_coe_of_schwartzMap :
    Differentiable ℝ (fourierIntegralInv a b g)
```

**`WaveVectorSpace.smooth_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L133).

```lean
lemma smooth_fourierIntegral_coe_of_schwartzMap (n : ℕ∞) : ContDiff ℝ n (fourierIntegral a b f)
```

**`WaveVectorSpace.smooth_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L137).

```lean
lemma smooth_fourierIntegralInv_coe_of_schwartzMap (n : ℕ∞) :
    ContDiff ℝ n (fourierIntegralInv a b g)
```

**`WaveVectorSpace.integrable_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L141).

```lean
lemma integrable_fourierIntegral_coe_of_schwartzMap : Integrable (fourierIntegral a b f)
```

**`WaveVectorSpace.integrable_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 144](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L144).

```lean
lemma integrable_fourierIntegralInv_coe_of_schwartzMap : Integrable (fourierIntegralInv a b g)
```

**`WaveVectorSpace.integrable_pow_mul_fourierIntegral_coe_of_schwartzMap`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L147).

```lean
lemma integrable_pow_mul_fourierIntegral_coe_of_schwartzMap (n : ℕ) :
    Integrable (fun k ↦ ‖k‖ ^ n * ‖fourierIntegral a b f k‖)
```

**`WaveVectorSpace.integrable_pow_mul_fourierIntegralInv_coe_of_schwartzMap`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L151).

```lean
lemma integrable_pow_mul_fourierIntegralInv_coe_of_schwartzMap (n : ℕ) :
    Integrable (fun x ↦ ‖x‖ ^ n * ‖fourierIntegralInv a b g x‖)
```

### A.3. Inversion

**`WaveVectorSpace.fourierSchwartzInv_fourierSchwartz_eq`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L163).

> The Fourier inversion formula: `𝓕⁻ (𝓕 f) = f` for `f : 𝓢(Space d, E)`.

```lean
lemma fourierSchwartzInv_fourierSchwartz_eq [CompleteSpace E] :
    fourierSchwartzInv a b 𝕜 (fourierSchwartz a b 𝕜 f) = f
```

**`WaveVectorSpace.fourierSchwartz_fourierSchwartzInv_eq`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L171).

> The Fourier inversion formula: `𝓕 (𝓕⁻ g) = g` for `g : 𝓢(WaveVectorSpace d, E)`.

```lean
lemma fourierSchwartz_fourierSchwartzInv_eq [CompleteSpace E] :
    fourierSchwartz a b 𝕜 (fourierSchwartzInv a b 𝕜 g) = g
```

### A.4. As a continuous linear equivalence

**`WaveVectorSpace.fourierSchwartzEquiv`**, a def, [line 186](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L186).

> The Fourier transform between Schwartz spaces as a continuous linear equivalence.

```lean
def fourierSchwartzEquiv : 𝓢(Space d, E) ≃L[𝕜] 𝓢(WaveVectorSpace d, E)
```

**`WaveVectorSpace.fourierSchwartzEquiv_apply`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L189).

```lean
lemma fourierSchwartzEquiv_apply : fourierSchwartzEquiv a b 𝕜 f = fourierSchwartz a b 𝕜 f
```

**`WaveVectorSpace.fourierSchwartzEquiv_symm_apply`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean#L191).

```lean
lemma fourierSchwartzEquiv_symm_apply :
    (fourierSchwartzEquiv a b 𝕜).symm g = fourierSchwartzInv a b 𝕜 g
```

## Depends on

- [Fourier transforms between `Space` and `WaveVectorSpace`](fourier-basic.md)

## Sources

- [Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/SchwartzMap.lean)
