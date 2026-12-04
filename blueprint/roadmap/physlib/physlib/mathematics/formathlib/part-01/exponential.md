---
declaration: module
origin: cited
lean: iteratedDeriv_exp_smul_const, ContinuousLinearMap.iteratedDeriv_comp_exp_smul_const, ContinuousLinearMap.iteratedDeriv_comp_exp_smul_const_zero
statement: formalized
proof: formalized
---

# Derivatives of the exponential in a Banach algebra

The module `Physlib.Mathematics.ForMathlib.Exponential`, [Physlib/Mathematics/ForMathlib/Exponential.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Exponential.lean): 3 declarations, 3 with a docstring.

> The derivatives of `t ↦ exp (t x)` at `0` give the powers of `x`.

## i. Overview

> In a complete normed algebra the `n`-th derivative of `t ↦ exp (t x)` is `exp (t x) xⁿ`. For a
> continuous linear map `L` the values `L (xⁿ)` are the moments of `x` under `L`. They are the
> derivatives at `0` of `t ↦ L (exp (t x))`.

## ii. Key results

> - `iteratedDeriv_exp_smul_const` : the `n`-th derivative of `t ↦ exp (t x)` is `exp (t x) xⁿ`.
> - `ContinuousLinearMap.iteratedDeriv_comp_exp_smul_const_zero` : the derivatives at `0` of
>   `t ↦ L (exp (t x))` are the moments `L (xⁿ)`.

## iv. References

> * None.

## A. Iterated derivatives of the exponential

**`iteratedDeriv_exp_smul_const`**, a lemma, [line 48](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Exponential.lean#L48).

> The `n`-th derivative of `t ↦ exp (t x)` is `exp (t x) xⁿ`.

```lean
lemma iteratedDeriv_exp_smul_const (x : 𝔸) (n : ℕ) (t : 𝕂) :
    iteratedDeriv n (fun u : 𝕂 ↦ NormedSpace.exp (u • x)) t = NormedSpace.exp (t • x) * x ^ n
```

**`ContinuousLinearMap.iteratedDeriv_comp_exp_smul_const`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Exponential.lean#L59).

> The `n`-th derivative of `t ↦ L (exp (t x))` is `L (exp (t x) xⁿ)`.

```lean
lemma iteratedDeriv_comp_exp_smul_const (L : 𝔸 →L[𝕂] F) (x : 𝔸) (n : ℕ) (t : 𝕂) :
    iteratedDeriv n (fun u : 𝕂 ↦ L (NormedSpace.exp (u • x))) t =
      L (NormedSpace.exp (t • x) * x ^ n)
```

**`ContinuousLinearMap.iteratedDeriv_comp_exp_smul_const_zero`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Exponential.lean#L71).

> The derivatives at `0` of `t ↦ L (exp (t x))` are the moments `L (xⁿ)`.

```lean
lemma iteratedDeriv_comp_exp_smul_const_zero (L : 𝔸 →L[𝕂] F) (x : 𝔸) (n : ℕ) :
    iteratedDeriv n (fun u : 𝕂 ↦ L (NormedSpace.exp (u • x))) 0 = L (x ^ n)
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/Exponential.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Exponential.lean)
