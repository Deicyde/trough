---
declaration: module
origin: cited
lean: Space.normRegularizedPow, Space.normRegularizedPow_eq, Space.norm_sq_add_unit_sq_pos, Space.normRegularizedPow_pos, Space.normRegularizedPow_hasTemperateGrowth, Space.normRegularizedPow_measurable, Space.normRegularizedPow_neg_two, Space.inv_norm_sq_add_sq_hasTemperateGrowth
statement: formalized
proof: formalized
---

# Regularized powers of the norm on space

The module `Physlib.SpaceAndTime.Space.Norm.Regularized`, [Physlib/SpaceAndTime/Space/Norm/Regularized.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean): 9 declarations, 7 with a docstring.

## i. Overview

> This file contains basic API for regularized powers of the norm on `Space d`, namely
> `x ↦ (‖x‖ ^ 2 + ε ^ 2) ^ (s / 2)`.

## ii. Key results

> - `normRegularizedPow` : The regularized norm power `x ↦ (‖x‖ ^ 2 + ε ^ 2) ^ (s / 2)`.
> - `normRegularizedPow_pos` : Positivity for nonzero regularization parameter.
> - `normRegularizedPow_hasTemperateGrowth` : Temperate growth of regularized norm powers.
> - `normRegularizedPow_measurable` : Measurability of regularized norm powers.
> - `normRegularizedPow_neg_two` : For `s = -2` it is `(‖x‖ ^ 2 + ε ^ 2)⁻¹`.
> - `inv_norm_sq_add_sq_hasTemperateGrowth` : `(‖x‖ ^ 2 + ε ^ 2)⁻¹` has temperate growth.
> - `deriv_normRegularizedPow` : Its derivative in the direction of a basis vector.

## iv. References

> * None.

## A. Regularized powers of the norm

**`Space.normRegularizedPow`**, a def, [line 52](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L52).

> Power of regularized norm, `(‖x‖² + ε²)^(s/2)`.

```lean
def normRegularizedPow (d : ℕ) (ε s : ℝ) : Space d → ℝ
```

**`Space.normRegularizedPow_eq`**, a lemma, [line 55](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L55).

```lean
lemma normRegularizedPow_eq (d : ℕ) (ε s : ℝ) :
    normRegularizedPow d ε s = fun x ↦ (‖x‖ ^ 2 + ε ^ 2) ^ (s / 2)
```

**`Space.norm_sq_add_unit_sq_pos`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L59).

> For a nonzero regularization parameter, `‖x‖² + ε²` is positive.

```lean
lemma norm_sq_add_unit_sq_pos {d : ℕ} (ε : ℝˣ) (x : Space d) : 0 < ‖x‖ ^ 2 + ε ^ 2
```

**`Space.normRegularizedPow_pos`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L63).

> The regularized norm power is positive for nonzero regularization parameter.

```lean
lemma normRegularizedPow_pos (d : ℕ) (ε : ℝˣ) (s : ℝ) (x : Space d) :
    0 < normRegularizedPow d ε s x
```

**`Space.normRegularizedPow_hasTemperateGrowth`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L68).

> The regularized norm power has temperate growth.

```lean
lemma normRegularizedPow_hasTemperateGrowth (d : ℕ) (ε : ℝˣ) (s : ℝ) :
    HasTemperateGrowth (normRegularizedPow d ε s)
```

**`Space.normRegularizedPow_measurable`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L82).

```lean
lemma normRegularizedPow_measurable (d : ℕ) (ε s : ℝ) :
    Measurable (normRegularizedPow d ε s)
```

**`Space.normRegularizedPow_neg_two`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L88).

> For `s = -2` the regularized norm power is the inverse of `‖x‖ ^ 2 + ε ^ 2`.

```lean
lemma normRegularizedPow_neg_two (d : ℕ) (ε : ℝ) :
    normRegularizedPow d ε (-2) = fun x ↦ (‖x‖ ^ 2 + ε ^ 2)⁻¹
```

**`Space.inv_norm_sq_add_sq_hasTemperateGrowth`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L94).

> The function `(‖x‖ ^ 2 + ε ^ 2)⁻¹` has temperate growth.

```lean
lemma inv_norm_sq_add_sq_hasTemperateGrowth {d : ℕ} (ε : ℝˣ) :
    (fun x : Space d => (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹).HasTemperateGrowth
```

**`Space.deriv_normRegularizedPow`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean#L99).

> The derivative of the regularized norm power in the direction of the basis vector `i`.

```lean
lemma deriv_normRegularizedPow (d : ℕ) (ε : ℝˣ) (s : ℝ) (i : Fin d) (x : Space d) :
    ∂[i] (normRegularizedPow d ε s) x = s * x i * normRegularizedPow d ε (s - 2) x
```

## Depends on

- [Derivatives on Space](../part-01/derivatives-basic.md)

## Sources

- [Physlib/SpaceAndTime/Space/Norm/Regularized.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Norm/Regularized.lean)
