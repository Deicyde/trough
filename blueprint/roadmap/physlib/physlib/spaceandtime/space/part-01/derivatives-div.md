---
declaration: module
origin: cited
lean: Space.div, Space.div_eq_sum_fderiv, Space.div_zero, Space.div_const, Space.div_add, Space.div_smul, Space.div_linear_map, Space.div_fun_smul
statement: formalized
proof: formalized
---

# Divergence on Space

The module `Physlib.SpaceAndTime.Space.Derivatives.Div`, [Physlib/SpaceAndTime/Space/Derivatives/Div.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean): 12 declarations, 4 with a docstring.

## i. Overview

> In this module we define the divergence operator on functions and
> distributions from `Space d` to `EuclideanSpace ℝ (Fin d)`, and prove various basic
> properties about it.

## ii. Key results

> - `div` : The divergence operator on functions from `Space d` to `EuclideanSpace ℝ (Fin d)`.
> - `distDiv` : The divergence operator on distributions from `Space d` to `EuclideanSpace ℝ (Fin d)`.
> - `div_fun_smul` : Product rule `∇ ⬝ (φ • f) = ⟪∇ φ, f⟫ + φ (∇ ⬝ f)`.
> - `distDiv_ofFunction` : The divergence of a distribution from a bounded function.

## iv. References

> * None.

## A. The divergence on functions

**`Space.div`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L60).

> The vector calculus operator `div`.

```lean
noncomputable def div {d} (f : Space d → EuclideanSpace ℝ (Fin d)) :
    Space d → ℝ
```

**`Space.div_eq_sum_fderiv`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L70).

```lean
lemma div_eq_sum_fderiv {d} (f : Space d → EuclideanSpace ℝ (Fin d))
    (hf : Differentiable ℝ f) (x : Space d) :
    (∇ ⬝ f) x = ∑ i, fderiv ℝ f x (basis i) i
```

### A.1. The divergence on the zero function

**`Space.div_zero`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L88).

```lean
lemma div_zero : ∇ ⬝ (0 : Space d → EuclideanSpace ℝ (Fin d)) = 0
```

### A.2. The divergence on a constant function

**`Space.div_const`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L101).

```lean
lemma div_const : ∇ ⬝ (fun _ : Space d => v) = 0
```

### A.3. The divergence distributes over addition

**`Space.div_add`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L113).

```lean
lemma div_add (f1 f2 : Space d → EuclideanSpace ℝ (Fin d))
    (hf1 : Differentiable ℝ f1) (hf2 : Differentiable ℝ f2) :
    ∇ ⬝ (f1 + f2) = ∇ ⬝ f1 + ∇ ⬝ f2
```

### A.4. The divergence distributes over scalar multiplication

**`Space.div_smul`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L135).

```lean
lemma div_smul (f : Space d → EuclideanSpace ℝ (Fin d)) (k : ℝ)
    (hf : Differentiable ℝ f) :
    ∇ ⬝ (k • f) = k • ∇ ⬝ f
```

### A.5. The divergence of a linear map is a linear map

**`Space.div_linear_map`**, a lemma, [line 156](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L156).

```lean
lemma div_linear_map (f : W → Space 3 → EuclideanSpace ℝ (Fin 3))
    (hf : ∀ w, Differentiable ℝ (f w))
    (hf' : IsLinearMap ℝ f) :
    IsLinearMap ℝ (fun w => ∇ ⬝ (f w))
```

### A.6. Product rule for divergence of a scalar-multiplied vector field

**`Space.div_fun_smul`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L177).

> Product rule for divergence: `∇ ⬝ (φ • f) = ⟪∇ φ, f⟫ + φ (∇ ⬝ f)` on `Space d`.

```lean
lemma div_fun_smul {d : ℕ} (φ : Space d → ℝ) (f : Space d → EuclideanSpace ℝ (Fin d))
    (hφ : Differentiable ℝ φ) (hf : Differentiable ℝ f) (x : Space d) :
    (∇ ⬝ (fun y => φ y • f y)) x = inner ℝ (∇ φ x) (f x) + φ x * (∇ ⬝ f) x
```

## B. Divergence of distributions

**`Space.distDiv`**, a def, [line 209](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L209).

> The divergence of a distribution `(Space d) →d[ℝ] (EuclideanSpace ℝ (Fin d))` as a distribution
> `(Space d) →d[ℝ] ℝ`.

```lean
noncomputable def distDiv {d} :
    ((Space d) →d[ℝ] (EuclideanSpace ℝ (Fin d))) →ₗ[ℝ] (Space d) →d[ℝ] ℝ
```

### B.1. Basic equalities

**`Space.distDiv_apply_eq_sum_fderivD`**, a lemma, [line 240](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L240).

```lean
lemma distDiv_apply_eq_sum_fderivD {d}
    (f : (Space d) →d[ℝ] EuclideanSpace ℝ (Fin d)) (η : 𝓢(Space d, ℝ)) :
    (∇ᵈ ⬝ f) η = ∑ i, fderivD ℝ f η (basis i) i
```

**`Space.distDiv_apply_eq_sum_distDeriv`**, a lemma, [line 245](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L245).

```lean
lemma distDiv_apply_eq_sum_distDeriv {d}
    (f : (Space d) →d[ℝ] EuclideanSpace ℝ (Fin d)) (η : 𝓢(Space d, ℝ)) :
    (∇ᵈ ⬝ f) η = ∑ i, ∂ᵈ[i] f η i
```

### B.2. Divergence on distributions from bounded functions

**`Space.distDiv_ofFunction`**, a lemma, [line 258](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean#L258).

> The divergence of a distribution from a bounded function.

```lean
lemma distDiv_ofFunction {d : ℕ} {f : Space d → EuclideanSpace ℝ (Fin d)}
    {hf : IsDistBounded f} (η : 𝓢(Space d, ℝ)) :
    (∇ᵈ ⬝ (distOfFunction f hf)) η =
    - ∫ x : Space d, ⟪f x, ∇ η x⟫_ℝ
```

## Depends on

- [Gradient of functions and distributions on `Space d`](derivatives-grad.md)
- [Distributions from functions on space](distoffunction.md)

## Sources

- [Physlib/SpaceAndTime/Space/Derivatives/Div.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Div.lean)
