---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.traceFunctional, ContinuousLinearMap.TraceClass.traceFunctional_apply, ContinuousLinearMap.TraceClass.traceFunctional_injective
statement: formalized
proof: formalized
---

# The functional of a trace-class operator

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Functional`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean): 3 declarations, 2 with a docstring.

> A trace-class operator `T` assigns the value `tr (A T)` to every bounded operator `A`.

## i. Overview

> Knowing a trace-class operator `T` is equivalent to knowing its functional `A ↦ tr (A T)`.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.traceFunctional` : the functional `A ↦ tr (A T)`.
> - `ContinuousLinearMap.TraceClass.traceFunctional_injective` : the functional determines `T`.

## iv. References

## A. The functional of a trace-class operator

**`ContinuousLinearMap.TraceClass.traceFunctional`**, a def, [line 44](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean#L44).

> The linear functional `A ↦ tr (A T)` on the bounded operators.

```lean
noncomputable def traceFunctional (T : TraceClass H) : (H →L[ℂ] H) →ₗ[ℂ] ℂ
```

**`ContinuousLinearMap.TraceClass.traceFunctional_apply`**, a lemma, [line 47](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean#L47).

```lean
lemma traceFunctional_apply (T : TraceClass H) (A : H →L[ℂ] H) :
    traceFunctional T A = trace (A • T)
```

## B. The functional determines the operator

**`ContinuousLinearMap.TraceClass.traceFunctional_injective`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean#L53).

> A trace-class operator is determined by its functional.

```lean
lemma traceFunctional_injective : Function.Injective (traceFunctional (H := H))
```

## Depends on

- [The trace of a trace-class operator](hilbertspace-traceclass-trace.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Functional.lean)
