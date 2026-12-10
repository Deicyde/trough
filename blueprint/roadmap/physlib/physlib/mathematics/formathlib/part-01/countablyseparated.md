---
declaration: module
origin: cited
lean: MeasurableSpace.instMeasurableSingletonClassOfCountablySeparated, MeasureTheory.IsZeroOneMeasure.exists_eq_dirac_of_countablySeparated
statement: formalized
proof: formalized
---

# Countably separated measurable spaces

The module `Physlib.Mathematics.ForMathlib.CountablySeparated`, [Physlib/Mathematics/ForMathlib/CountablySeparated.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CountablySeparated.lean): 2 declarations, 2 with a docstring.

> In a countably separated space countably many measurable sets tell all points apart.

## i. Overview

> Points of a countably separated space are measurable. A nonzero measure that only takes the values
> `0` and `1` is then a Dirac measure. Mathlib proves the second statement only for standard Borel
> spaces. Every standard Borel space is countably separated, so the statement here is more general.

## ii. Key results

> - `MeasurableSpace.instMeasurableSingletonClassOfCountablySeparated` : points of a countably
>   separated space are measurable.
> - `MeasureTheory.IsZeroOneMeasure.exists_eq_dirac_of_countablySeparated` : on a countably separated
>   space a nonzero zero-one measure is a Dirac measure.

## iv. References

> * None.

## A. Measurable points

**`MeasurableSpace.instMeasurableSingletonClassOfCountablySeparated`**, an instance, [line 50](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CountablySeparated.lean#L50).

> Points of a countably separated space are measurable.

```lean
instance (priority := 50) MeasurableSpace.instMeasurableSingletonClassOfCountablySeparated :
    MeasurableSingletonClass α
```

## B. Zero-one measures are Dirac measures

**`MeasureTheory.IsZeroOneMeasure.exists_eq_dirac_of_countablySeparated`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CountablySeparated.lean#L61).

> On a countably separated space a nonzero zero-one measure is a Dirac measure.

```lean
lemma exists_eq_dirac_of_countablySeparated : ∃ x, μ = Measure.dirac x
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/CountablySeparated.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CountablySeparated.lean)
