---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.traceFunctional, ContinuousLinearMap.TraceClass.traceFunctional_apply, ContinuousLinearMap.TraceClass.traceFunctional_injective
statement: formalized
proof: formalized
---

# The functional of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Functional`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean): 3 declarations, 2 with a docstring.

> A trace-class operator `T` assigns the value `tr (A T)` to every bounded operator `A`.

## i. Overview

> Knowing a trace-class operator `T` is equivalent to knowing its functional `A ↦ tr (A T)`.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.traceFunctional` : the functional `A ↦ tr (A T)`.
> - `ContinuousLinearMap.TraceClass.traceFunctional_injective` : the functional determines `T`.

## iv. References

## A. The functional of a trace-class operator

**`ContinuousLinearMap.TraceClass.traceFunctional`**, a def, [line 44](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean#L44).

> The continuous linear functional `A ↦ tr (A T)` on the bounded operators.

```lean
noncomputable def traceFunctional : TraceClass H →ₗ[ℂ] StrongDual ℂ (H →L[ℂ] H)
```

**`ContinuousLinearMap.TraceClass.traceFunctional_apply`**, a lemma, [line 50](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean#L50).

```lean
lemma traceFunctional_apply (T : TraceClass H) (A : H →L[ℂ] H) :
    traceFunctional T A = trace (A • T)
```

## B. The functional determines the operator

**`ContinuousLinearMap.TraceClass.traceFunctional_injective`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean#L56).

> A trace-class operator is determined by its functional.

```lean
lemma traceFunctional_injective : Function.Injective (traceFunctional (H := H))
```

## Depends on

- [The trace of a trace-class operator](hilbertspace-traceclass-trace.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean)
