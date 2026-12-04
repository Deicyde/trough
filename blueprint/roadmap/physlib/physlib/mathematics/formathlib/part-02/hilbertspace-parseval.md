---
declaration: module
origin: cited
lean: HilbertBasis.hasSum_norm_sq_inner, HilbertBasis.summable_norm_sq_inner
statement: formalized
proof: formalized
---

# Parseval's identity

The module `Physlib.Mathematics.ForMathlib.HilbertSpace.Parseval`, [Physlib/Mathematics/ForMathlib/HilbertSpace/Parseval.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/Parseval.lean): 2 declarations, 2 with a docstring.

> For a Hilbert basis `bᵢ` every vector `v` satisfies `∑ |⟪bᵢ, v⟫|² = ‖v‖²`.

## i. Overview

> This file proves Parseval's identity. Applied to vectors `xₙ` it shows that the double sum
> `∑ |⟪bᵢ, xₙ⟫|²` over `i` and `n` is finite if `∑ ‖xₙ‖²` is finite.

## ii. Key results

> - `HilbertBasis.hasSum_norm_sq_inner` : Parseval's identity.
> - `HilbertBasis.summable_norm_sq_inner` : the double sum `∑ |⟪bᵢ, xₙ⟫|²` is finite.

## iv. References

> * None.

## A. Parseval's identity

**`HilbertBasis.hasSum_norm_sq_inner`**, a lemma, [line 46](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/Parseval.lean#L46).

> Parseval's identity `∑ |⟪bᵢ, v⟫|² = ‖v‖²`.

```lean
lemma hasSum_norm_sq_inner (b : HilbertBasis ι 𝕜 H) (v : H) :
    HasSum (fun i ↦ ‖⟪b i, v⟫_𝕜‖ ^ 2) (‖v‖ ^ 2)
```

**`HilbertBasis.summable_norm_sq_inner`**, a lemma, [line 52](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/Parseval.lean#L52).

> If `∑ ‖xₙ‖²` is finite, then so is the double sum `∑ |⟪bᵢ, xₙ⟫|²`.

```lean
lemma summable_norm_sq_inner (b : HilbertBasis ι 𝕜 H)
    (hx : Summable fun n ↦ ‖x n‖ ^ 2) : Summable fun p : ℕ × ι ↦ ‖⟪b p.2, x p.1⟫_𝕜‖ ^ 2
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/HilbertSpace/Parseval.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/HilbertSpace/Parseval.lean)
