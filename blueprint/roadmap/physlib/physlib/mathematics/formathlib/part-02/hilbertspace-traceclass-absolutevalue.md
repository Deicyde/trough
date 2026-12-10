---
declaration: module
origin: cited
lean: ContinuousLinearMap.IsTraceClass.iff_summable_of_nonneg, ContinuousLinearMap.IsTraceClass.abs_iff, ContinuousLinearMap.IsTraceClass.iff_summable_abs
statement: formalized
proof: formalized
---

# The absolute value of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.AbsoluteValue`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean): 3 declarations, 3 with a docstring.

> An operator `T` is trace class exactly when the diagonal sum of `|T|` is finite.

## i. Overview

> A positive operator is trace class exactly when the sum of its diagonal entries in a Hilbert basis
> is finite. The polar decomposition gives `T = V |T|` and `|T| = V⋆ T`, so `T` is trace class
> exactly when the positive operator `|T|` is trace class.

## ii. Key results

> - `ContinuousLinearMap.IsTraceClass.iff_summable_of_nonneg` : positive trace-class operators.
> - `ContinuousLinearMap.IsTraceClass.abs_iff` : `|T|` is trace class exactly when `T` is.
> - `ContinuousLinearMap.IsTraceClass.iff_summable_abs` : trace-class operators by the diagonal sum
>   of their absolute value.

## iv. References

## A. Positive operators

**`ContinuousLinearMap.IsTraceClass.iff_summable_of_nonneg`**, a lemma, [line 50](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L50).

> A positive operator is trace class exactly when its diagonal sum is finite.

```lean
lemma iff_summable_of_nonneg (hT : 0 ≤ T) (b : HilbertBasis ι ℂ H) :
    T.IsTraceClass ↔ Summable fun i ↦ ⟪b i, T (b i)⟫_ℂ
```

## B. The absolute value

**`ContinuousLinearMap.IsTraceClass.abs_iff`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L67).

> The absolute value of an operator is trace class exactly when the operator is.

```lean
lemma abs_iff : (CFC.abs T).IsTraceClass ↔ T.IsTraceClass
```

**`ContinuousLinearMap.IsTraceClass.iff_summable_abs`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean#L75).

> An operator is trace class exactly when the diagonal sum of its absolute value is finite.

```lean
lemma iff_summable_abs (b : HilbertBasis ι ℂ H) :
    T.IsTraceClass ↔ Summable fun i ↦ ⟪b i, CFC.abs T (b i)⟫_ℂ
```

## Depends on

- [Trace-class operators (Physlib)](hilbertspace-traceclass-basic.md)

## Proof depends on

- [Polar decomposition](hilbertspace-polardecomposition.md)
- [The ideal of trace-class operators](hilbertspace-traceclass-ideal.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/AbsoluteValue.lean)
