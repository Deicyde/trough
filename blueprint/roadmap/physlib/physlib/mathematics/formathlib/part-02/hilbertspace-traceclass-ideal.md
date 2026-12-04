---
declaration: module
origin: cited
lean: ContinuousLinearMap.traceClassIdeal, ContinuousLinearMap.TraceClass, ContinuousLinearMap.TraceClass.toOperator, ContinuousLinearMap.TraceClass.toOperator_injective, ContinuousLinearMap.TraceClass.isTraceClass, ContinuousLinearMap.TraceClass.ofOperator, ContinuousLinearMap.TraceClass.toOperator_ofOperator
statement: formalized
proof: formalized
---

# The ideal of trace-class operators

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Ideal`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean): 11 declarations (4 instances with no name), 4 with a docstring.

> The trace-class operators are a left ideal of the bounded operators.

## i. Overview

> Sums of trace-class operators and their products with bounded operators are trace class. The
> trace-class operators are therefore a left ideal and a bounded operator `A` acts on a trace-class
> operator `T` by `A • T`. They have their own type, since their natural norm is not the operator
> norm.

## ii. Key results

> - `ContinuousLinearMap.traceClassIdeal` : the left ideal of trace-class operators.
> - `ContinuousLinearMap.TraceClass` : the space of trace-class operators.
> - `ContinuousLinearMap.TraceClass.toOperator` : the inclusion into the bounded operators.

## iv. References

> * None.

## A. The left ideal

**`ContinuousLinearMap.traceClassIdeal`**, a def, [line 49](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L49).

> The trace-class operators as a left ideal of the bounded operators.

```lean
def traceClassIdeal : Submodule (H →L[ℂ] H) (H →L[ℂ] H)
```

## B. The space of trace-class operators

**`ContinuousLinearMap.TraceClass`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L59).

> The space of trace-class operators. It does not carry the operator norm.

```lean
def TraceClass : Type _
```

**An instance with no name**, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L63).

```lean
instance : AddCommGroup (TraceClass H)
```

**An instance with no name**, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L65).

```lean
instance : Module (H →L[ℂ] H) (TraceClass H)
```

**An instance with no name**, [line 68](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L68).

```lean
instance : Module ℂ (TraceClass H)
```

**An instance with no name**, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L70).

```lean
instance : IsScalarTower ℂ (H →L[ℂ] H) (TraceClass H)
```

**`ContinuousLinearMap.TraceClass.toOperator`**, a def, [line 74](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L74).

> The inclusion of the trace class into the bounded operators.

```lean
def toOperator : TraceClass H →ₗ[H →L[ℂ] H] H →L[ℂ] H
```

**`ContinuousLinearMap.TraceClass.toOperator_injective`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L76).

```lean
lemma toOperator_injective : Function.Injective (toOperator (H := H))
```

**`ContinuousLinearMap.TraceClass.isTraceClass`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L78).

```lean
lemma isTraceClass (T : TraceClass H) : (toOperator T).IsTraceClass
```

**`ContinuousLinearMap.TraceClass.ofOperator`**, a def, [line 81](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L81).

> A trace-class bounded operator as an element of the trace class.

```lean
def ofOperator (T : H →L[ℂ] H) (hT : T.IsTraceClass) : TraceClass H
```

**`ContinuousLinearMap.TraceClass.toOperator_ofOperator`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L84).

```lean
lemma toOperator_ofOperator (T : H →L[ℂ] H) (hT : T.IsTraceClass) :
    toOperator (ofOperator T hT) = T
```

## Depends on

- [Trace-class operators (Physlib)](hilbertspace-traceclass-basic.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean)
