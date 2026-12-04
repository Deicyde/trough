---
declaration: module
origin: cited
lean: lp.instPartialOrder, lp.sqrtRe, lp.star_sqrtRe_mul_self, lp.instStarOrderedRing, lp.instCommCStarSubalgebra, lp.instStarOrderedSubalgebra, lp.measurableSubalgebra, lp.isClosed_measurableSubalgebra
statement: formalized
proof: formalized
---

# The pointwise star order on bounded functions

The module `Physlib.Mathematics.ForMathlib.LpStarOrder`, [Physlib/Mathematics/ForMathlib/LpStarOrder.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean): 9 declarations (1 instance with no name), 9 with a docstring.

> Bounded complex functions are ordered pointwise, and this order is their star order.

## i. Overview

> The bounded complex functions `lp (fun _ : X ↦ ℂ) ∞` on a type `X` form a commutative
> C⋆-algebra. Ordering them pointwise makes them a star-ordered ring: a bounded function is
> positive exactly when it is the square of the square root of its real part. Every closed
> star subalgebra is then a commutative C⋆-algebra with the same star order. On a measurable space
> the bounded measurable functions form such a closed star subalgebra.

## ii. Key results

> - `lp.instStarOrderedRing` : the pointwise order on bounded complex functions is the star order.
> - `lp.instStarOrderedSubalgebra` : a closed star subalgebra carries the pointwise star order.
> - `lp.measurableSubalgebra` : the closed star subalgebra of bounded measurable functions.

## iv. References

## A. The pointwise order

**`lp.instPartialOrder`**, an instance, [line 55](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L55).

> Bounded functions are ordered pointwise.

```lean
noncomputable instance instPartialOrder : PartialOrder (lp (fun _ : X ↦ ℂ) ∞)
```

**An instance with no name**, [line 59](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L59).

> Adding a bounded function preserves the pointwise order.

```lean
instance : IsOrderedAddMonoid (lp (fun _ : X ↦ ℂ) ∞)
```

**`lp.sqrtRe`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L63).

> The pointwise square root of the real part of a bounded function.

```lean
noncomputable def sqrtRe (f : lp (fun _ : X ↦ ℂ) ∞) : lp (fun _ : X ↦ ℂ) ∞
```

**`lp.star_sqrtRe_mul_self`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L70).

> A positive bounded function is the square of its square root.

```lean
lemma star_sqrtRe_mul_self {f : lp (fun _ : X ↦ ℂ) ∞} (hf : 0 ≤ f) :
    star (sqrtRe f) * sqrtRe f = f
```

**`lp.instStarOrderedRing`**, an instance, [line 80](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L80).

> The pointwise order is the star order: positive bounded functions are squares.

```lean
noncomputable instance instStarOrderedRing : StarOrderedRing (lp (fun _ : X ↦ ℂ) ∞)
```

## B. Closed subalgebras

**`lp.instCommCStarSubalgebra`**, an instance, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L88).

> A closed algebra of bounded functions is a commutative C⋆-algebra.

```lean
noncomputable instance instCommCStarSubalgebra : CommCStarAlgebra S
```

**`lp.instStarOrderedSubalgebra`**, an instance, [line 92](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L92).

> A closed algebra of bounded functions carries the pointwise star order.

```lean
noncomputable instance instStarOrderedSubalgebra : StarOrderedRing S
```

## C. Bounded measurable functions

**`lp.measurableSubalgebra`**, a def, [line 103](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L103).

> The bounded measurable complex functions on `X`.

```lean
noncomputable def measurableSubalgebra : StarSubalgebra ℂ (lp (fun _ : X ↦ ℂ) ∞)
```

**`lp.isClosed_measurableSubalgebra`**, an instance, [line 113](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean#L113).

> A uniform limit of bounded measurable functions is measurable.

```lean
instance isClosed_measurableSubalgebra :
    IsClosed (measurableSubalgebra X : Set (lp (fun _ : X ↦ ℂ) ∞))
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/LpStarOrder.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/LpStarOrder.lean)
