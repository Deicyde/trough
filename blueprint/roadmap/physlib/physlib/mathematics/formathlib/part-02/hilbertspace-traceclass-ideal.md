---
declaration: module
origin: cited
lean: ContinuousLinearMap.traceClassIdeal, ContinuousLinearMap.TraceClass, ContinuousLinearMap.TraceClass.toOperator, ContinuousLinearMap.TraceClass.toOperator_injective, ContinuousLinearMap.TraceClass.isTraceClass, ContinuousLinearMap.TraceClass.ofOperator, ContinuousLinearMap.TraceClass.toOperator_ofOperator, ContinuousLinearMap.TraceClass.mulRight
statement: formalized
proof: formalized
---

# The ideal of trace-class operators

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Ideal`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean): 13 declarations (4 instances with no name), 5 with a docstring.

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

**`ContinuousLinearMap.traceClassIdeal`**, a def, [line 50](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L50).

> The trace-class operators as a left ideal of the bounded operators.

```lean
def traceClassIdeal : Submodule (H →L[ℂ] H) (H →L[ℂ] H)
```

## B. The space of trace-class operators

**`ContinuousLinearMap.TraceClass`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L60).

> The space of trace-class operators. It does not carry the operator norm.

```lean
def TraceClass : Type _
```

**An instance with no name**, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L64).

```lean
instance : AddCommGroup (TraceClass H)
```

**An instance with no name**, [line 66](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L66).

```lean
instance : Module (H →L[ℂ] H) (TraceClass H)
```

**An instance with no name**, [line 69](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L69).

```lean
instance : Module ℂ (TraceClass H)
```

**An instance with no name**, [line 71](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L71).

```lean
instance : IsScalarTower ℂ (H →L[ℂ] H) (TraceClass H)
```

**`ContinuousLinearMap.TraceClass.toOperator`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L75).

> The inclusion of the trace class into the bounded operators.

```lean
def toOperator : TraceClass H →ₗ[H →L[ℂ] H] H →L[ℂ] H
```

**`ContinuousLinearMap.TraceClass.toOperator_injective`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L77).

```lean
lemma toOperator_injective : Function.Injective (toOperator (H := H))
```

**`ContinuousLinearMap.TraceClass.isTraceClass`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L79).

```lean
lemma isTraceClass (T : TraceClass H) : (toOperator T).IsTraceClass
```

**`ContinuousLinearMap.TraceClass.ofOperator`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L82).

> A trace-class bounded operator as an element of the trace class.

```lean
def ofOperator (T : H →L[ℂ] H) (hT : T.IsTraceClass) : TraceClass H
```

**`ContinuousLinearMap.TraceClass.toOperator_ofOperator`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L85).

```lean
lemma toOperator_ofOperator (T : H →L[ℂ] H) (hT : T.IsTraceClass) :
    toOperator (ofOperator T hT) = T
```

## C. Right multiplication

**`ContinuousLinearMap.TraceClass.mulRight`**, a def, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L93).

> Multiplication by a bounded operator on the right.

```lean
def mulRight (A : H →L[ℂ] H) (T : TraceClass H) : TraceClass H
```

**`ContinuousLinearMap.TraceClass.toOperator_mulRight`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean#L98).

```lean
lemma toOperator_mulRight (A : H →L[ℂ] H) (T : TraceClass H) :
    toOperator (mulRight A T) = toOperator T * A
```

## Depends on

- [Trace-class operators (Physlib)](hilbertspace-traceclass-basic.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Ideal.lean)
