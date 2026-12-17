---
declaration: module
origin: cited
lean: QFT.Wick.Vacuum, QFT.Wick.Vacuum.twoPoint, QFT.Wick.Vacuum.twoPoint_eq_ite, QFT.Wick.Vacuum.expect_timeContract, QFT.Wick.Vacuum.expect_timeContract_mul, QFT.Wick.Vacuum.uncontractedListGet_eq_nil_iff, QFT.Wick.Vacuum.expect_wickTerm, QFT.Wick.Vacuum.timeOrder_eq_sum
statement: formalized
proof: formalized
---

# Vacuum expectation of Wick terms

The module `PhyslibAlpha.QFT.Wick.Vacuum`, [PhyslibAlpha/QFT/Wick/Vacuum.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean): 10 declarations, 8 with a docstring.

> Evaluate time-ordered words as scalar sums over complete pairings.

## i. Overview

> A single time contraction acts as a scalar under vacuum expectation.
> Applying this rule one pair at a time leaves a normal-ordered word.
> Only the empty word contributes, and its coefficient retains the Wick sign.

## ii. Key results

> - `Vacuum.timeOrder_eq_sum` expresses a correlator in terms of two-point functions.
> - `Vacuum.timeOrder_eq_pairings` indexes the same sum by generated partner maps.

## iv. References

> - Physlib, `FieldSpecification.wicks_theorem` and `WickContraction.wickTerm`.

## A. Vacuum expectation and two-point functions

**`QFT.Wick.Vacuum`**, a structure, [line 47](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L47).

> A normalized linear functional annihilating nonempty normal products and
> factoring out a single time contraction on the left.

```lean
structure Vacuum (𝓕 : FieldSpecification) where
  /-- Expectation on the Wick algebra. -/
  expect : 𝓕.WickAlgebra →ₗ[ℂ] ℂ
  /-- The empty word has unit expectation. -/
  one : expect 1 = 1
  /-- Nonempty normal products have zero vacuum expectation. -/
  normal : ∀ φs : List 𝓕.FieldOp, φs ≠ [] → expect (𝓝(ofFieldOpList φs)) = 0
  /-- A contracted pair acts by its scalar expectation. -/
  contract_mul : ∀ (φ ψ : 𝓕.FieldOp) (X : 𝓕.WickAlgebra),
    expect (WickAlgebra.timeContract φ ψ * X) = expect (WickAlgebra.timeContract φ ψ) * expect X
```

**`QFT.Wick.Vacuum.twoPoint`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L62).

> Vacuum expectation of the time-ordered two-field word.

```lean
def twoPoint (φ ψ : 𝓕.FieldOp) : ℂ
```

**`QFT.Wick.Vacuum.twoPoint_eq_ite`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L66).

> The ordering relation selects the raw product. Exchanging two fields contributes
> their statistics sign, independently of the sign of the full pairing.

```lean
lemma twoPoint_eq_ite (φ ψ : 𝓕.FieldOp) :
    v.twoPoint φ ψ = if timeOrderRel φ ψ then v.expect (ofFieldOp φ * ofFieldOp ψ)
      else FieldStatistic.exchangeSign (𝓕.fieldOpStatistic φ) (𝓕.fieldOpStatistic ψ) *
        v.expect (ofFieldOp ψ * ofFieldOp φ)
```

**`QFT.Wick.Vacuum.expect_timeContract`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L78).

```lean
lemma expect_timeContract (φ ψ : 𝓕.FieldOp) :
    v.expect (WickAlgebra.timeContract φ ψ) = v.twoPoint φ ψ
```

**`QFT.Wick.Vacuum.expect_timeContract_mul`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L88).

> Strip off all contractions while leaving the remaining operator untouched.

```lean
lemma expect_timeContract_mul (c : WickContraction φs.length) (X : 𝓕.WickAlgebra) :
    v.expect (↑c.timeContract * X) =
      (∏ a : c.val, v.twoPoint (φs.get (c.fstFieldOfContract a))
        (φs.get (c.sndFieldOfContract a))) * v.expect X
```

## B. Full contractions

**`QFT.Wick.Vacuum.uncontractedListGet_eq_nil_iff`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L103).

```lean
lemma uncontractedListGet_eq_nil_iff (c : WickContraction φs.length) :
    [c]ᵘᶜ = [] ↔ c.IsFull
```

**`QFT.Wick.Vacuum.expect_wickTerm`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L110).

> A Wick term contributes precisely its signed product when all slots are paired.

```lean
lemma expect_wickTerm (c : WickContraction φs.length) :
    v.expect c.wickTerm = if c.IsFull then
      c.sign * ∏ a : c.val, v.twoPoint (φs.get (c.fstFieldOfContract a))
        (φs.get (c.sndFieldOfContract a)) else 0
```

**`QFT.Wick.Vacuum.timeOrder_eq_sum`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L122).

> The vacuum Wick expansion in native full contractions.

```lean
lemma timeOrder_eq_sum (φs : List 𝓕.FieldOp) :
    v.expect (𝓣(ofFieldOpList φs)) =
      ∑ c : {c : WickContraction φs.length // c.IsFull},
        c.val.sign * ∏ a : c.val.val, v.twoPoint (φs.get (c.val.fstFieldOfContract a))
          (φs.get (c.val.sndFieldOfContract a))
```

**`QFT.Wick.Vacuum.timeOrder_eq_pairings`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L137).

> Enumerate the scalar expansion by the partner maps returned by `pairings`.

```lean
lemma timeOrder_eq_pairings (φs : List 𝓕.FieldOp) :
    v.expect (𝓣(ofFieldOpList φs)) =
      ((pairings (n := φs.length) (fun _ _ => true)).attach.map fun p =>
        let c := (unrestrictedEquiv φs.length p).val
        c.sign * ∏ a : c.val, v.twoPoint (φs.get (c.fstFieldOfContract a))
          (φs.get (c.sndFieldOfContract a))).sum
```

**`QFT.Wick.Vacuum.wickTerms_expect_sum`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean#L151).

> Evaluating the enumerated Wick terms gives the same scalar sum as complete pairings.

```lean
lemma wickTerms_expect_sum (φs : List 𝓕.FieldOp) :
    ((wickTerms φs).map v.expect).sum =
      ∑ c : {c : WickContraction φs.length // c.IsFull},
        c.val.sign * ∏ a : c.val.val, v.twoPoint (φs.get (c.val.fstFieldOfContract a))
          (φs.get (c.val.sndFieldOfContract a))
```

## Depends on

- [Complete Wick contractions of labelled slots](wickequiv.md)
- [Time-ordered products of labelled fields](wickterms.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Vacuum.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Vacuum.lean)
