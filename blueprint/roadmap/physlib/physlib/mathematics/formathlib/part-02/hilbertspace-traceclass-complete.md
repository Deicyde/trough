---
declaration: module
origin: cited
lean: ContinuousLinearMap.TraceClass.hasSum_norm, ContinuousLinearMap.TraceClass.exists_norm_le_of_tendsto, ContinuousLinearMap.TraceClass.instCompleteSpace
statement: formalized
proof: formalized
---

# Completeness of the trace class

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Complete`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean): 3 declarations, 3 with a docstring.

> The trace class is complete in the trace norm.

## i. Overview

> A Cauchy sequence in the trace norm also converges in the operator norm. A bound on the trace norm
> survives such a limit. So the limit is trace class and the sequence converges to it in the trace
> norm.

## ii. Key results

> - `ContinuousLinearMap.TraceClass.exists_norm_le_of_tendsto` : a bound on the trace norm survives
>   limits in the operator norm.
> - `ContinuousLinearMap.TraceClass.instCompleteSpace` : the trace class is complete.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis, Section
>   VI.6. [ref: Reed1972]

## A. Limits in the operator norm

**`ContinuousLinearMap.TraceClass.hasSum_norm`**, a lemma, [line 51](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean#L51).

> The trace norm is the sum of the diagonal entries of the absolute value.

```lean
lemma hasSum_norm (T : TraceClass H) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i ↦ (⟪b i, CFC.abs (toOperator T) (b i)⟫_ℂ).re) ‖T‖
```

**`ContinuousLinearMap.TraceClass.exists_norm_le_of_tendsto`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean#L57).

> An operator-norm limit of trace-class operators with trace norm at most `C` is trace class
> with trace norm at most `C`.

```lean
lemma exists_norm_le_of_tendsto {u : ι → TraceClass H} {l : Filter ι} [l.NeBot]
    {A : H →L[ℂ] H} {C : ℝ} (hA : Tendsto (toOperator ∘ u) l (𝓝 A))
    (hC : ∀ᶠ i in l, ‖u i‖ ≤ C) : ∃ T : TraceClass H, toOperator T = A ∧ ‖T‖ ≤ C
```

## B. Completeness

**`ContinuousLinearMap.TraceClass.instCompleteSpace`**, an instance, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean#L81).

> The trace class is complete in the trace norm.

```lean
instance instCompleteSpace : CompleteSpace (TraceClass H)
```

## Depends on

- [The trace norm](hilbertspace-traceclass-norm.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Complete.lean)
