---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.norm_traceFunctional, ContinuousLinearMap.TraceClass.norm_mulRight_le, ContinuousLinearMap.TraceClass.isometry_traceFunctional, ContinuousLinearMap.TraceClass.norm_trace_smul_le_norm, ContinuousLinearMap.TraceClass.norm_le_of_forall, ContinuousLinearMap.TraceClass.norm_eq_trace_abs, ContinuousLinearMap.TraceClass.norm_eq_trace_of_nonneg, ContinuousLinearMap.TraceClass.norm_trace_le
statement: formalized
proof: formalized
---

# The trace norm

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Norm`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean): 16 declarations (4 instances with no name), 11 with a docstring.

> The trace norm of `T` is the norm of the functional `A ↦ tr (A T)` on the bounded operators.

## i. Overview

> The functional `A ↦ tr (A T)` determines `T`, so its operator norm is a norm on the trace class.
> This norm equals `tr |T|`. For a positive operator it equals `tr T`.
>
> The trace norm is at least the operator norm. Adjoints preserve it and multiplication by a bounded
> operator `A` on either side increases it by at most the factor `‖A‖`.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.isometry_traceFunctional` : the trace functional is an isometry.
> - `ContinuousLinearMap.TraceClass.norm_eq_trace_abs` : the trace norm is the trace of `|T|`.
> - `ContinuousLinearMap.TraceClass.continuous_trace` : the trace is continuous in the trace norm.
> - `ContinuousLinearMap.TraceClass.norm_toOperator_le` : the operator norm is at most the trace norm.
> - `ContinuousLinearMap.TraceClass.norm_mulRight_le` : the estimate `‖T A‖ ≤ ‖T‖ ‖A‖`. The
>   estimate `‖A T‖ ≤ ‖A‖ ‖T‖` is `norm_smul_le`.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis, Section
>   VI.6. [ref: Reed1972]

## A. The trace norm

**An instance with no name**, [line 55](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L55).

```lean
noncomputable instance : NormedAddCommGroup (TraceClass H)
```

**An instance with no name**, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L58).

```lean
noncomputable instance : NormedSpace ℂ (TraceClass H)
```

**`ContinuousLinearMap.TraceClass.norm_traceFunctional`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L61).

> The trace norm of `T` is the norm of its functional.

```lean
lemma norm_traceFunctional (T : TraceClass H) : ‖traceFunctional T‖ = ‖T‖
```

**An instance with no name**, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L63).

```lean
instance : NormedStarGroup (TraceClass H)
```

**An instance with no name**, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L70).

```lean
instance : IsBoundedSMul (H →L[ℂ] H) (TraceClass H)
```

**`ContinuousLinearMap.TraceClass.norm_mulRight_le`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L80).

> Multiplication on the right increases the trace norm by at most the operator norm.

```lean
lemma norm_mulRight_le (A : H →L[ℂ] H) (T : TraceClass H) : ‖mulRight A T‖ ≤ ‖T‖ * ‖A‖
```

**`ContinuousLinearMap.TraceClass.isometry_traceFunctional`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L85).

> The functional of a trace-class operator is an isometry in the trace norm.

```lean
lemma isometry_traceFunctional : Isometry (traceFunctional (H := H))
```

**`ContinuousLinearMap.TraceClass.norm_trace_smul_le_norm`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L89).

> The trace norm bounds the trace of `A T`.

```lean
lemma norm_trace_smul_le_norm (A : H →L[ℂ] H) (T : TraceClass H) :
    ‖trace (A • T)‖ ≤ ‖T‖ * ‖A‖
```

**`ContinuousLinearMap.TraceClass.norm_le_of_forall`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L94).

> The trace norm is the smallest bound of the functional.

```lean
lemma norm_le_of_forall {T : TraceClass H} {C : ℝ} (hC : 0 ≤ C)
    (h : ∀ A : H →L[ℂ] H, ‖trace (A • T)‖ ≤ C * ‖A‖) : ‖T‖ ≤ C
```

**`ContinuousLinearMap.TraceClass.norm_eq_trace_abs`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L99).

> The trace norm is the trace of the absolute value.

```lean
lemma norm_eq_trace_abs (T : TraceClass H) : ‖T‖ = (trace T.abs).re
```

**`ContinuousLinearMap.TraceClass.norm_eq_trace_of_nonneg`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L107).

> The trace norm of a positive operator is its trace.

```lean
lemma norm_eq_trace_of_nonneg {T : TraceClass H} (hT : 0 ≤ toOperator T) :
    ‖T‖ = (trace T).re
```

**`ContinuousLinearMap.TraceClass.norm_trace_le`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L113).

> The trace is at most the trace norm.

```lean
lemma norm_trace_le (T : TraceClass H) : ‖trace T‖ ≤ ‖T‖
```

**`ContinuousLinearMap.TraceClass.continuous_trace`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L118).

> The trace is continuous in the trace norm.

```lean
lemma continuous_trace : Continuous (trace (H := H))
```

## B. Comparison with the operator norm

**`ContinuousLinearMap.TraceClass.norm_toOperator_le`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L124).

> The operator norm is at most the trace norm.

```lean
lemma norm_toOperator_le (T : TraceClass H) : ‖toOperator T‖ ≤ ‖T‖
```

**`ContinuousLinearMap.TraceClass.toOperatorL`**, a def, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L132).

> The inclusion of the trace class into the bounded operators is continuous.

```lean
noncomputable def toOperatorL : TraceClass H →L[ℂ] H →L[ℂ] H
```

**`ContinuousLinearMap.TraceClass.toOperatorL_apply`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean#L135).

```lean
lemma toOperatorL_apply (T : TraceClass H) : toOperatorL T = toOperator T
```

## Depends on

- [The functional of a trace-class operator](hilbertspace-traceclass-functional.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Norm.lean)
