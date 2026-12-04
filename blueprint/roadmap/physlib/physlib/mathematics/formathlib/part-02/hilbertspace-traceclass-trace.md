---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.trace, ContinuousLinearMap.TraceClass.trace_eq_tsum, ContinuousLinearMap.TraceClass.hasSum_trace, ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace
statement: formalized
proof: formalized
---

# The trace of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Trace`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean): 4 declarations, 4 with a docstring.

> The trace is the sum of the diagonal entries in any Hilbert basis.

## i. Overview

> A trace-class operator is a sum of rank-one operators `T = ∑ |xₙ⟩⟨yₙ|`. Its diagonal entries sum to
> `∑ ⟪yₙ, xₙ⟫` in every Hilbert basis, so the trace does not depend on the basis. In finite
> dimensions it is the usual trace.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.trace` : the trace as a linear map.
> - `ContinuousLinearMap.TraceClass.hasSum_trace` : the trace in any Hilbert basis.
> - `ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace` : the trace in finite dimensions.

## iv. References

> * None.

## A. The trace

**`ContinuousLinearMap.TraceClass.trace`**, a def, [line 51](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L51).

> The trace of a trace-class operator.

```lean
noncomputable def trace : TraceClass H →ₗ[ℂ] ℂ
```

**`ContinuousLinearMap.TraceClass.trace_eq_tsum`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L61).

> The trace of a sum of rank-one operators `|xₙ⟩⟨yₙ|` is the sum of `⟪yₙ, xₙ⟫`.

```lean
lemma trace_eq_tsum {x y : ℕ → H} {T : TraceClass H} (h : HasRankOneSum x y (toOperator T)) :
    trace T = ∑' n, ⟪y n, x n⟫_ℂ
```

**`ContinuousLinearMap.TraceClass.hasSum_trace`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L66).

> The trace is the sum of the diagonal entries in any Hilbert basis.

```lean
lemma hasSum_trace (T : TraceClass H) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i ↦ ⟪b i, toOperator T (b i)⟫_ℂ) (trace T)
```

**`ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L73).

> In finite dimensions the trace is the usual trace.

```lean
lemma trace_eq_linearMap_trace [FiniteDimensional ℂ H] (T : TraceClass H) :
    trace T = LinearMap.trace ℂ H (toOperator T).toLinearMap
```

## Depends on

- [The ideal of trace-class operators](hilbertspace-traceclass-ideal.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean)
