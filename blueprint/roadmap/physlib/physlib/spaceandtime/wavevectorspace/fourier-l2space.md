---
declaration: module
origin: cited
lean: WaveVectorSpace.fourierL2, WaveVectorSpace.fourierL2_toL2_eq, WaveVectorSpace.fourierL2_symm_toL2_eq, WaveVectorSpace.norm_fourierL2_map, WaveVectorSpace.norm_fourierL2_symm_map, WaveVectorSpace.fourierL2ₗᵢ, WaveVectorSpace.fourierL2ₗᵢ_toL2_eq, WaveVectorSpace.fourierL2ₗᵢ_symm_toL2_eq
statement: formalized
proof: formalized
---

# Fourier transforms between `L²(Space d, E)` and `L²(WaveVectorSpace d, E)`

The module `Physlib.SpaceAndTime.WaveVectorSpace.Fourier.L2Space`, [Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean): 9 declarations, 2 with a docstring.

## i. Overview

> In this module are defined two versions of the Fourier transform between the $L^2$ spaces
> `Space d →₂[volume] E` and `WaveVectorSpace d →₂[volume] E`. The first is the continuous linear
> equivalence `fourierL2` (depending on two parameters `a : ℝ` and `b : ℝˣ`) obtained
> by extending the Fourier transform between the corresponding Schwartz spaces along `toLpCLM`.
> The norm of an $L^2$ function and of its Fourier transform are related by a multiplicative
> constant depending on `a`. For `a = 0` the constant is one and the Fourier transform is upgraded
> to the linear isometry equivalence `fourierL2ₗᵢ`, depending only on the parameter `b : ℝˣ`.

## ii. Key results

> - `fourierL2` : The Fourier transform between $L^2$ spaces as a continuous linear equivalence,
>   depending on two parameters `a : ℝ` and `b : ℝˣ`.
> - `norm_fourierL2_map`/`norm_fourierL2_symm_map` : The norms of an $L^2$ function and its
>   (inverse) Fourier transform are equal up to a multiplicative constant depending on `a`.
> - `fourierL2ₗᵢ` : The Fourier transform between $L^2$ spaces as a linear isometry equivalence,
>   depending on the parameter `b : ℝˣ`.

## iv. References

## A. As a continuous linear equivalence

**`WaveVectorSpace.fourierL2`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L63).

> The Fourier transform between L2 spaces as a continuous linear equivalence.

```lean
def fourierL2 : (Space d →₂[volume] E) ≃L[ℂ] WaveVectorSpace d →₂[volume] E
```

**`WaveVectorSpace.fourierL2_toL2_eq`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L73).

```lean
lemma fourierL2_toL2_eq (f : 𝓢(Space d, E)) :
    fourierL2 a b (f.toLp 2) = (fourierSchwartz a b ℂ f).toLp 2
```

**`WaveVectorSpace.fourierL2_symm_toL2_eq`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L78).

```lean
lemma fourierL2_symm_toL2_eq (g : 𝓢(WaveVectorSpace d, E)) :
    (fourierL2 a b).symm (g.toLp 2) = (fourierSchwartzInv a b ℂ g).toLp 2
```

### A.1. a.e.-equality with Fourier integrals

### A.2. Norms

**`WaveVectorSpace.norm_fourierL2_map`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L100).

```lean
lemma norm_fourierL2_map (f : Space d →₂[volume] E) :
    ‖fourierL2 a b f‖ = (2 * π) ^ (a * d / 2) * ‖f‖
```

**`WaveVectorSpace.norm_fourierL2_symm_map`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L108).

```lean
lemma norm_fourierL2_symm_map (g : WaveVectorSpace d →₂[volume] E) :
    ‖(fourierL2 a b).symm g‖ = (2 * π) ^ (-a * d / 2) * ‖g‖
```

## B. As a linear isometry equivalence

**`WaveVectorSpace.fourierL2ₗᵢ`**, a def, [line 120](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L120).

> The Fourier transform between L2 spaces as a linear isometry equivalence.

```lean
def fourierL2ₗᵢ : (Space d →₂[volume] E) ≃ₗᵢ[ℂ] WaveVectorSpace d →₂[volume] E
```

**`WaveVectorSpace.fourierL2ₗᵢ_toL2_eq`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L128).

```lean
lemma fourierL2ₗᵢ_toL2_eq (f : 𝓢(Space d, E)) :
    fourierL2ₗᵢ b (f.toLp 2) = (fourierSchwartzEquiv 0 b ℂ f).toLp 2
```

**`WaveVectorSpace.fourierL2ₗᵢ_symm_toL2_eq`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L133).

```lean
lemma fourierL2ₗᵢ_symm_toL2_eq (g : 𝓢(WaveVectorSpace d, E)):
    (fourierL2ₗᵢ b).symm (g.toLp 2) = (fourierSchwartzEquiv 0 b ℂ |>.symm g).toLp 2
```

**`WaveVectorSpace.toContinuousLinearEquiv_fourierL2ₗᵢ`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean#L138).

```lean
lemma toContinuousLinearEquiv_fourierL2ₗᵢ :
    (fourierL2ₗᵢ (d := d) b (E := E)).toContinuousLinearEquiv = fourierL2 0 b
```

## Depends on

- [Fourier transforms between `𝓢(Space d, E)` and `𝓢(WaveVectorSpace d, E)`](fourier-schwartzmap.md)

## Sources

- [Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/WaveVectorSpace/Fourier/L2Space.lean)
