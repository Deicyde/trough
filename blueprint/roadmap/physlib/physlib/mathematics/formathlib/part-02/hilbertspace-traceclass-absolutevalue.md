---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.abs, ContinuousLinearMap.TraceClass.toOperator_abs, ContinuousLinearMap.IsTraceClass.iff_summable_of_nonneg, ContinuousLinearMap.IsTraceClass.abs_iff, ContinuousLinearMap.IsTraceClass.iff_summable_abs
statement: formalized
proof: formalized
---

# The absolute value of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.AbsoluteValue`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean): 5 declarations, 5 with a docstring.

> An operator `T` is trace class exactly when the diagonal sum of `|T|` is finite.

## i. Overview

> A positive operator is trace class exactly when the sum of its diagonal entries in a Hilbert basis
> is finite. The polar decomposition gives `T = V |T|` and `|T| = V⋆ T`, so `T` is trace class
> exactly when the positive operator `|T|` is trace class.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.abs` : the absolute value `|T|` as a trace-class operator.
> - `ContinuousLinearMap.IsTraceClass.iff_summable_of_nonneg` : positive trace-class operators.
> - `ContinuousLinearMap.IsTraceClass.abs_iff` : `|T|` is trace class exactly when `T` is.
> - `ContinuousLinearMap.IsTraceClass.iff_summable_abs` : trace-class operators by the diagonal sum
>   of their absolute value.

## iv. References

## A. The trace-class absolute value

**`ContinuousLinearMap.TraceClass.abs`**, a def, [line 52](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L52).

> The absolute value `|T|` of a trace-class operator `T` as a trace-class operator.

```lean
noncomputable def TraceClass.abs (T : TraceClass H) : TraceClass H
```

**`ContinuousLinearMap.TraceClass.toOperator_abs`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L56).

> The operator of `|T|` is the absolute value of the operator of `T`.

```lean
lemma TraceClass.toOperator_abs (T : TraceClass H) :
    TraceClass.toOperator T.abs = CFC.abs (TraceClass.toOperator T)
```

## B. Positive operators

**`ContinuousLinearMap.IsTraceClass.iff_summable_of_nonneg`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L65).

> A positive operator is trace class exactly when its diagonal sum is finite.

```lean
lemma iff_summable_of_nonneg (hT : 0 ≤ T) (b : HilbertBasis ι ℂ H) :
    T.IsTraceClass ↔ Summable fun i ↦ ⟪b i, T (b i)⟫_ℂ
```

## C. The absolute value

**`ContinuousLinearMap.IsTraceClass.abs_iff`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L82).

> The absolute value of an operator is trace class exactly when the operator is.

```lean
lemma abs_iff : (CFC.abs T).IsTraceClass ↔ T.IsTraceClass
```

**`ContinuousLinearMap.IsTraceClass.iff_summable_abs`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L90).

> An operator is trace class exactly when the diagonal sum of its absolute value is finite.

```lean
lemma iff_summable_abs (b : HilbertBasis ι ℂ H) :
    T.IsTraceClass ↔ Summable fun i ↦ ⟪b i, CFC.abs T (b i)⟫_ℂ
```

## Depends on

- [Polar decomposition](hilbertspace-polardecomposition.md)
- [The ideal of trace-class operators](hilbertspace-traceclass-ideal.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean)
