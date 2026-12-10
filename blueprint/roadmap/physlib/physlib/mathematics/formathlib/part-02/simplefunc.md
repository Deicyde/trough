---
declaration: module
origin: cited
lean: MeasureTheory.SimpleFunc.realApprox, MeasureTheory.SimpleFunc.monotone_realApprox, MeasureTheory.SimpleFunc.tendsto_realApprox, MeasureTheory.SimpleFunc.sum_range_mul_indicator
statement: formalized
proof: formalized
---

# Real simple approximations

The module `Physlib.Mathematics.ForMathlib.SimpleFunc`, [Physlib/Mathematics/ForMathlib/SimpleFunc.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/SimpleFunc.lean): 4 declarations, 3 with a docstring.

> A nonnegative measurable real function is the increasing limit of simple functions. Every simple
> function is a finite combination of indicators of its level sets.

## i. Overview

> `realApprox` applies `ENNReal.toReal` to Mathlib's `SimpleFunc.eapprox` of `ENNReal.ofReal ∘ f`.

## ii. Key results

> - `MeasureTheory.SimpleFunc.realApprox` : increasing real simple approximations.
> - `MeasureTheory.SimpleFunc.tendsto_realApprox` : they converge to the function.
> - `MeasureTheory.SimpleFunc.sum_range_mul_indicator` : a simple function is a finite
>   combination of indicators of its level sets.

## iv. References

## A. Increasing approximations

**`MeasureTheory.SimpleFunc.realApprox`**, a def, [line 48](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/SimpleFunc.lean#L48).

> The increasing real simple approximations of a function, the real parts of `eapprox`.

```lean
noncomputable def realApprox (f : α → ℝ) (n : ℕ) : SimpleFunc α ℝ
```

**`MeasureTheory.SimpleFunc.monotone_realApprox`**, a lemma, [line 51](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/SimpleFunc.lean#L51).

```lean
lemma monotone_realApprox (f : α → ℝ) : Monotone (realApprox f)
```

**`MeasureTheory.SimpleFunc.tendsto_realApprox`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/SimpleFunc.lean#L56).

> The real simple approximations of a nonnegative measurable function converge to it.

```lean
lemma tendsto_realApprox {f : α → ℝ} (hf : Measurable f) {x : α} (h0 : 0 ≤ f x) :
    Tendsto (realApprox f · x) atTop (𝓝 (f x))
```

## B. Level sets

**`MeasureTheory.SimpleFunc.sum_range_mul_indicator`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/SimpleFunc.lean#L66).

> A simple function is the sum over its values of the value times the indicator of its level
> set.

```lean
lemma sum_range_mul_indicator (f : SimpleFunc α ℝ) (x : α) :
    ∑ y ∈ f.range, y * (f ⁻¹' {y}).indicator 1 x = f x
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/SimpleFunc.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/SimpleFunc.lean)
