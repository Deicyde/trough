---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.trace, ContinuousLinearMap.TraceClass.trace_eq_tsum, ContinuousLinearMap.TraceClass.hasSum_trace, ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace, ContinuousLinearMap.TraceClass.trace_rankOne_smul, ContinuousLinearMap.TraceClass.trace_mulRight, ContinuousLinearMap.TraceClass.trace_nonneg, ContinuousLinearMap.TraceClass.trace_smul_eq_sqrt
statement: formalized
proof: formalized
---

# The trace of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Trace`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean): 9 declarations, 9 with a docstring.

> The trace is the sum of the diagonal entries in any Hilbert basis.

## i. Overview

> A trace-class operator is a sum of rank-one operators `T = ∑ |xₙ⟩⟨yₙ|`. Its diagonal entries sum to
> `∑ ⟪yₙ, xₙ⟫` in every Hilbert basis, so the trace does not depend on the basis. In finite
> dimensions it is the usual trace.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.trace` : the trace as a linear map.
> - `ContinuousLinearMap.TraceClass.hasSum_trace` : the trace in any Hilbert basis.
> - `ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace` : the trace in finite dimensions.
> - `ContinuousLinearMap.TraceClass.trace_rankOne_smul` : the trace against a rank-one operator.
> - `ContinuousLinearMap.TraceClass.trace_mulRight` : cyclicity of the trace.
> - `ContinuousLinearMap.TraceClass.trace_smul_nonneg` : positivity of the trace pairing.

## iv. References

> * None.

## A. The trace

**`ContinuousLinearMap.TraceClass.trace`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L57).

> The trace of a trace-class operator.

```lean
noncomputable def trace : TraceClass H →ₗ[ℂ] ℂ
```

**`ContinuousLinearMap.TraceClass.trace_eq_tsum`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L67).

> The trace of a sum of rank-one operators `|xₙ⟩⟨yₙ|` is the sum of `⟪yₙ, xₙ⟫`.

```lean
lemma trace_eq_tsum {x y : ℕ → H} {T : TraceClass H} (h : HasRankOneSum x y (toOperator T)) :
    trace T = ∑' n, ⟪y n, x n⟫_ℂ
```

**`ContinuousLinearMap.TraceClass.hasSum_trace`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L72).

> The trace is the sum of the diagonal entries in any Hilbert basis.

```lean
lemma hasSum_trace (T : TraceClass H) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i ↦ ⟪b i, toOperator T (b i)⟫_ℂ) (trace T)
```

**`ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L79).

> In finite dimensions the trace is the usual trace.

```lean
lemma trace_eq_linearMap_trace [FiniteDimensional ℂ H] (T : TraceClass H) :
    trace T = LinearMap.trace ℂ H (toOperator T).toLinearMap
```

## B. Traces of products

**`ContinuousLinearMap.TraceClass.trace_rankOne_smul`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L88).

> The trace of `|x⟩⟨y| T` is the matrix element `⟪y, T x⟫`.

```lean
lemma trace_rankOne_smul (T : TraceClass H) (x y : H) :
    trace (rankOne ℂ x y • T) = ⟪y, toOperator T x⟫_ℂ
```

**`ContinuousLinearMap.TraceClass.trace_mulRight`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L96).

> The trace is cyclic.

```lean
lemma trace_mulRight (A : H →L[ℂ] H) (T : TraceClass H) :
    trace (mulRight A T) = trace (A • T)
```

**`ContinuousLinearMap.TraceClass.trace_nonneg`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L103).

> The trace of a positive operator is nonnegative.

```lean
lemma trace_nonneg {T : TraceClass H} (hT : 0 ≤ toOperator T) : 0 ≤ trace T
```

**`ContinuousLinearMap.TraceClass.trace_smul_eq_sqrt`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L108).

> The trace of `A T` is the trace of `√A T √A` for a positive operator `A`.

```lean
lemma trace_smul_eq_sqrt {A : H →L[ℂ] H} (hA : 0 ≤ A) (T : TraceClass H) :
    trace (A • T) = trace (mulRight (CFC.sqrt A) (CFC.sqrt A • T))
```

**`ContinuousLinearMap.TraceClass.trace_smul_nonneg`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L113).

> The trace of a product of two positive operators is nonnegative.

```lean
lemma trace_smul_nonneg {A : H →L[ℂ] H} (hA : 0 ≤ A) {T : TraceClass H}
    (hT : 0 ≤ toOperator T) : 0 ≤ trace (A • T)
```

## Depends on

- [The ideal of trace-class operators](hilbertspace-traceclass-ideal.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean)
