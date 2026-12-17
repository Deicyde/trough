---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.trace, ContinuousLinearMap.TraceClass.trace_eq_tsum, ContinuousLinearMap.TraceClass.hasSum_trace, ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace, ContinuousLinearMap.TraceClass.trace_star, ContinuousLinearMap.TraceClass.trace_rankOne_smul, ContinuousLinearMap.TraceClass.trace_mulRight, ContinuousLinearMap.TraceClass.trace_nonneg
statement: formalized
proof: formalized
---

# The trace of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Trace`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean): 13 declarations, 13 with a docstring.

> The trace is the sum of the diagonal entries in any Hilbert basis.

## i. Overview

> A trace-class operator is a sum of rank-one operators `T = ∑ |xₙ⟩⟨yₙ|`. Its diagonal entries sum to
> `∑ ⟪yₙ, xₙ⟫` in every Hilbert basis, so the trace does not depend on the basis. In finite
> dimensions it is the usual trace.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.trace` : the trace as a linear map.
> - `ContinuousLinearMap.TraceClass.hasSum_trace` : the trace in any Hilbert basis.
> - `ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace` : the trace in finite dimensions.
> - `ContinuousLinearMap.TraceClass.trace_star` : the trace of the adjoint.
> - `ContinuousLinearMap.TraceClass.trace_rankOne_smul` : the trace against a rank-one operator.
> - `ContinuousLinearMap.TraceClass.trace_mulRight` : cyclicity of the trace.
> - `ContinuousLinearMap.TraceClass.trace_smul_nonneg` : positivity of the trace pairing.
> - `ContinuousLinearMap.TraceClass.norm_trace_smul_le` : the bound `‖tr (A T)‖ ≤ tr |T| ‖A‖`.

## iv. References

> * None.

## A. The trace

**`ContinuousLinearMap.TraceClass.trace`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L59).

> The trace of a trace-class operator.

```lean
noncomputable def trace : TraceClass H →ₗ[ℂ] ℂ
```

**`ContinuousLinearMap.TraceClass.trace_eq_tsum`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L69).

> The trace of a sum of rank-one operators `|xₙ⟩⟨yₙ|` is the sum of `⟪yₙ, xₙ⟫`.

```lean
lemma trace_eq_tsum {x y : κ → H} {T : TraceClass H} (h : HasRankOneSum x y (toOperator T)) :
    trace T = ∑' n, ⟪y n, x n⟫_ℂ
```

**`ContinuousLinearMap.TraceClass.hasSum_trace`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L74).

> The trace is the sum of the diagonal entries in any Hilbert basis.

```lean
lemma hasSum_trace (T : TraceClass H) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i ↦ ⟪b i, toOperator T (b i)⟫_ℂ) (trace T)
```

**`ContinuousLinearMap.TraceClass.trace_eq_linearMap_trace`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L81).

> In finite dimensions the trace is the usual trace.

```lean
lemma trace_eq_linearMap_trace [FiniteDimensional ℂ H] (T : TraceClass H) :
    trace T = LinearMap.trace ℂ H (toOperator T).toLinearMap
```

**`ContinuousLinearMap.TraceClass.trace_star`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L88).

> The trace of the adjoint is the complex conjugate of the trace.

```lean
lemma trace_star (T : TraceClass H) : trace (star T) = star (trace T)
```

## B. Traces of products

**`ContinuousLinearMap.TraceClass.trace_rankOne_smul`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L96).

> The trace of `|x⟩⟨y| T` is the matrix element `⟪y, T x⟫`.

```lean
lemma trace_rankOne_smul (T : TraceClass H) (x y : H) :
    trace (rankOne ℂ x y • T) = ⟪y, toOperator T x⟫_ℂ
```

**`ContinuousLinearMap.TraceClass.trace_mulRight`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L104).

> The trace is cyclic.

```lean
lemma trace_mulRight (A : H →L[ℂ] H) (T : TraceClass H) :
    trace (mulRight A T) = trace (A • T)
```

**`ContinuousLinearMap.TraceClass.trace_nonneg`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L111).

> The trace of a positive operator is nonnegative.

```lean
lemma trace_nonneg {T : TraceClass H} (hT : 0 ≤ toOperator T) : 0 ≤ trace T
```

**`ContinuousLinearMap.TraceClass.trace_smul_eq_sqrt`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L116).

> The trace of `A T` is the trace of `√A T √A` for a positive operator `A`.

```lean
lemma trace_smul_eq_sqrt {A : H →L[ℂ] H} (hA : 0 ≤ A) (T : TraceClass H) :
    trace (A • T) = trace (mulRight (CFC.sqrt A) (CFC.sqrt A • T))
```

**`ContinuousLinearMap.TraceClass.trace_smul_nonneg`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L121).

> The trace of a product of two positive operators is nonnegative.

```lean
lemma trace_smul_nonneg {A : H →L[ℂ] H} (hA : 0 ≤ A) {T : TraceClass H}
    (hT : 0 ≤ toOperator T) : 0 ≤ trace (A • T)
```

## C. The bound by the absolute value

**`ContinuousLinearMap.TraceClass.hasSum_norm_sqrt_abs_sq`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L129).

> The squares `‖√|T| bᵢ‖²` sum to the trace of `|T|` in every Hilbert basis `bᵢ`.

```lean
lemma hasSum_norm_sqrt_abs_sq (T : TraceClass H) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i ↦ ‖(CFC.sqrt (CFC.abs (toOperator T)) : H →L[ℂ] H) (b i)‖ ^ 2)
      (trace T.abs).re
```

**`ContinuousLinearMap.TraceClass.hasRankOneSum_polarFactor`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L139).

> The polar decomposition `T = V √|T| √|T|` writes `T` as the sum of the rank-one operators
> `|V √|T| bᵢ⟩⟨√|T| bᵢ|` over a Hilbert basis `bᵢ`.

```lean
lemma hasRankOneSum_polarFactor (T : TraceClass H) (b : HilbertBasis ι ℂ H) :
    HasRankOneSum
      (polarFactor (toOperator T) ∘ (CFC.sqrt (CFC.abs (toOperator T)) : H →L[ℂ] H) ∘ b)
      ((CFC.sqrt (CFC.abs (toOperator T)) : H →L[ℂ] H) ∘ b) (toOperator T)
```

**`ContinuousLinearMap.TraceClass.norm_trace_smul_le`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean#L152).

> The trace of `A T` is at most the trace of `|T|` times `‖A‖`.

```lean
lemma norm_trace_smul_le (A : H →L[ℂ] H) (T : TraceClass H) :
    ‖trace (A • T)‖ ≤ (trace T.abs).re * ‖A‖
```

## Depends on

- [The absolute value of a trace-class operator](hilbertspace-traceclass-absolutevalue.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Trace.lean)
