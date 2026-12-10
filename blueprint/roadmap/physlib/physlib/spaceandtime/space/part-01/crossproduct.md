---
declaration: module
origin: cited
lean: Space.fderiv_cross_commute, Space.time_deriv_cross_commute, Space.inner_cross_self, Space.inner_self_cross, Space.contDiff_cross
statement: formalized
proof: formalized
---

# The cross product on Euclidean vectors in three dimensions

The module `Physlib.SpaceAndTime.Space.CrossProduct`, [Physlib/SpaceAndTime/Space/CrossProduct.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean): 5 declarations, 3 with a docstring.

## i. Overview

> We define the cross product on `EuclideanSpace ℝ (Fin 3)`, prove that it preserves continuous
> differentiability, and describe its interaction with time derivatives and inner products.

## ii. Key results

> - `⨯ₑ₃` : The cross product on `EuclideanSpace ℝ (Fin 3)`.
> - `contDiff_cross` : The pointwise cross product of two `Cⁿ` vector fields is `Cⁿ`.
> - `time_deriv_cross_commute` : Time derivatives move out of cross products.
> - `inner_cross_self` : Inner product of a vector with the cross product of another vector
>   and itself is zero.
> - `inner_self_cross` : Inner product of a vector with the cross product of itself
>   and another vector is zero.

## iv. References

> * None.

## A. The notation for the cross product

## B. Time derivatives move out of cross products

**`Space.fderiv_cross_commute`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean#L65).

> Cross product and fderiv commute.

```lean
lemma fderiv_cross_commute {t : Time} {s : EuclideanSpace ℝ (Fin 3)}
    {f : Time → EuclideanSpace ℝ (Fin 3)} (hf : Differentiable ℝ f) :
    s ⨯ₑ₃ (fderiv ℝ (fun t' => f t') t) 1
    = fderiv ℝ (fun t' => s ⨯ₑ₃ (f t')) t 1
```

**`Space.time_deriv_cross_commute`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean#L104).

> Cross product and time derivative commute.

```lean
lemma time_deriv_cross_commute {s : EuclideanSpace ℝ (Fin 3)} {f : Time → EuclideanSpace ℝ (Fin 3)}
    (hf : Differentiable ℝ f) :
    s ⨯ₑ₃ (∂ₜ (fun t => f t) t) = ∂ₜ (fun t => s ⨯ₑ₃ (f t)) t
```

## C. Inner product of vectors with cross products involving themselves

**`Space.inner_cross_self`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean#L117).

```lean
lemma inner_cross_self (v w : EuclideanSpace ℝ (Fin 3)) :
    inner ℝ v (w ⨯ₑ₃ v) = 0
```

**`Space.inner_self_cross`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean#L125).

```lean
lemma inner_self_cross (v w : EuclideanSpace ℝ (Fin 3)) :
    inner ℝ v (v ⨯ₑ₃ w) = 0
```

## D. Continuous differentiability of cross products

**`Space.contDiff_cross`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean#L141).

> The pointwise cross product of two `Cⁿ` vector fields is `Cⁿ`.

```lean
lemma contDiff_cross {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    {n : WithTop ENat} {v w : X → EuclideanSpace ℝ (Fin 3)}
    (hv : ContDiff ℝ n v) (hw : ContDiff ℝ n w) :
    ContDiff ℝ n (fun x => v x ⨯ₑ₃ w x)
```

## Depends on

- [Time Derivatives](../../time/derivatives.md)

## Sources

- [Physlib/SpaceAndTime/Space/CrossProduct.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/CrossProduct.lean)
