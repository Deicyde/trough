---
declaration: module
origin: cited
lean: ContinuousLinearMap.HasRankOneSum, ContinuousLinearMap.IsTraceClass, ContinuousLinearMap.HasRankOneSum.summable_inner_mul_inner, ContinuousLinearMap.HasRankOneSum.hasSum_inner, ContinuousLinearMap.HasRankOneSum.mul_left, ContinuousLinearMap.HasRankOneSum.star, ContinuousLinearMap.HasRankOneSum.mul_right, ContinuousLinearMap.HasRankOneSum.of_hilbertBasis
statement: formalized
proof: formalized
---

# Trace-class operators (Physlib)

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.TraceClass.Basic`, [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean): 13 declarations, 13 with a docstring.

> The sums of rank-one operators that have a trace.

## i. Overview

> The rank-one operator `|x⟩⟨y|` maps a vector `v` to `⟪y, v⟫ x` and has trace `⟪y, x⟫`. A sum of
> rank-one operators `T = ∑ |xₙ⟩⟨yₙ|` should therefore have the trace `∑ ⟪yₙ, xₙ⟫`. This sum is
> finite if `x` and `y` have finite `ℓ²` norm, so if `∑ ‖xₙ‖²` and `∑ ‖yₙ‖²` are finite. Such an
> operator `T` is called trace class. Its diagonal entries sum to `∑ ⟪yₙ, xₙ⟫` in every Hilbert
> basis.

## ii. Key results

> - `ContinuousLinearMap.HasRankOneSum` : the sum `T = ∑ |xₙ⟩⟨yₙ|` with finite `ℓ²` norms.
> - `ContinuousLinearMap.IsTraceClass` : the trace-class operators.
> - `ContinuousLinearMap.HasRankOneSum.hasSum_inner` : the diagonal sum is the same in every basis.
> - `ContinuousLinearMap.IsTraceClass.add` : the sum of two trace-class operators is trace class.
> - `ContinuousLinearMap.IsTraceClass.mul` : a condition for a product to be trace class.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis, Section
>   VI.6. [ref: Reed1972]

## A. Trace-class operators

**`ContinuousLinearMap.HasRankOneSum`**, a structure, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L59).

> The operator `T` is the sum `∑ |xₙ⟩⟨yₙ|` and both `∑ ‖xₙ‖²` and `∑ ‖yₙ‖²` are finite.

```lean
structure HasRankOneSum (x y : κ → H) (T : H →L[ℂ] H) : Prop where
  /-- The sum `∑ ‖xₙ‖²` is finite. -/
  left : Summable fun n ↦ ‖x n‖ ^ 2
  /-- The sum `∑ ‖yₙ‖²` is finite. -/
  right : Summable fun n ↦ ‖y n‖ ^ 2
  /-- The operator `T` is the sum `∑ |xₙ⟩⟨yₙ|`. -/
  hasSum : HasSum (fun n ↦ rankOne ℂ (x n) (y n)) T
```

**`ContinuousLinearMap.IsTraceClass`**, a def, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L69).

> An operator is trace class if it is a sum `∑ |xₙ⟩⟨yₙ|` with finite `∑ ‖xₙ‖²` and
> `∑ ‖yₙ‖²`.

```lean
def IsTraceClass (T : H →L[ℂ] H) : Prop
```

## B. The diagonal sum does not depend on the basis

**`ContinuousLinearMap.HasRankOneSum.summable_inner_mul_inner`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L78).

> The double series of the diagonal entries converges absolutely.

```lean
lemma summable_inner_mul_inner (h : HasRankOneSum x y T) (b : HilbertBasis ι ℂ H) :
    Summable fun p : κ × ι ↦ ⟪y p.1, b p.2⟫_ℂ * ⟪b p.2, x p.1⟫_ℂ
```

**`ContinuousLinearMap.HasRankOneSum.hasSum_inner`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L86).

> The sum of the diagonal entries `⟪bᵢ, T bᵢ⟫` is `∑ ⟪yₙ, xₙ⟫` in every Hilbert basis.

```lean
lemma hasSum_inner (h : HasRankOneSum x y T) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i ↦ ⟪b i, T (b i)⟫_ℂ) (∑' n, ⟪y n, x n⟫_ℂ)
```

## C. Products with bounded operators and adjoints

**`ContinuousLinearMap.HasRankOneSum.mul_left`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L96).

> The product `A T` is the sum of the rank-one operators `|A xₙ⟩⟨yₙ|`.

```lean
lemma mul_left (h : HasRankOneSum x y T) (A : H →L[ℂ] H) : HasRankOneSum (A ∘ x) y (A * T)
```

**`ContinuousLinearMap.HasRankOneSum.star`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L107).

> The adjoint `T⋆` is the sum of the rank-one operators `|yₙ⟩⟨xₙ|`.

```lean
lemma star (h : HasRankOneSum x y T) : HasRankOneSum y x (star T)
```

**`ContinuousLinearMap.HasRankOneSum.mul_right`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L113).

> The product `T A` is the sum of the rank-one operators `|xₙ⟩⟨A⋆ yₙ|`.

```lean
lemma mul_right (h : HasRankOneSum x y T) (A : H →L[ℂ] H) :
    HasRankOneSum x (A.adjoint ∘ y) (T * A)
```

**`ContinuousLinearMap.HasRankOneSum.of_hilbertBasis`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L119).

> Inserting a Hilbert basis `bᵢ` writes the product `R S` as the sum of the rank-one operators
> `|R bᵢ⟩⟨S⋆ bᵢ|` when `∑ ‖R bᵢ‖²` and `∑ ‖S⋆ bᵢ‖²` are finite.

```lean
lemma of_hilbertBasis {R S : H →L[ℂ] H} (b : HilbertBasis ι ℂ H)
    (hR : Summable fun i ↦ ‖R (b i)‖ ^ 2) (hS : Summable fun i ↦ ‖S.adjoint (b i)‖ ^ 2) :
    HasRankOneSum (R ∘ b) (S.adjoint ∘ b) (R * S)
```

## D. The diagonal of a trace-class operator

**`ContinuousLinearMap.IsTraceClass.summable_inner`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L139).

> The diagonal of a trace-class operator is summable in every Hilbert basis.

```lean
lemma summable_inner (hT : T.IsTraceClass) (b : HilbertBasis ι ℂ H) :
    Summable fun i ↦ ⟪b i, T (b i)⟫_ℂ
```

## E. Constructing trace-class operators

**`ContinuousLinearMap.IsTraceClass.of_hasSum`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L148).

> A sum `∑ |xₖ⟩⟨yₖ|` with finite `∑ ‖xₖ‖²` and `∑ ‖yₖ‖²` is trace class, even if there are
> uncountably many `k`. Only countably many `xₖ` are nonzero.

```lean
lemma of_hasSum {x y : κ → H} (hx : Summable fun k ↦ ‖x k‖ ^ 2)
    (hy : Summable fun k ↦ ‖y k‖ ^ 2) (h : HasSum (fun k ↦ rankOne ℂ (x k) (y k)) T) :
    T.IsTraceClass
```

**`ContinuousLinearMap.IsTraceClass.add`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L164).

> The sum of two trace-class operators is trace class.

```lean
lemma add (hS : S.IsTraceClass) (hT : T.IsTraceClass) : (S + T).IsTraceClass
```

**`ContinuousLinearMap.IsTraceClass.mul`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L175).

> The product `R S` is trace class if `∑ ‖R bᵢ‖²` and `∑ ‖S⋆ bᵢ‖²` are finite for a Hilbert
> basis `bᵢ`. It is the sum of the rank-one operators `|R bᵢ⟩⟨S⋆ bᵢ|`.

```lean
lemma mul {R S : H →L[ℂ] H} (b : HilbertBasis ι ℂ H)
    (hR : Summable fun i ↦ ‖R (b i)‖ ^ 2) (hS : Summable fun i ↦ ‖S.adjoint (b i)‖ ^ 2) :
    (R * S).IsTraceClass
```

**`ContinuousLinearMap.IsTraceClass.star`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean#L181).

> The adjoint of a trace-class operator is trace class.

```lean
lemma star (hT : T.IsTraceClass) : (star T).IsTraceClass
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Proof depends on

- [Parseval's identity](hilbertspace-parseval.md)

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/HilbertSpace/TraceClass/Basic.lean)
