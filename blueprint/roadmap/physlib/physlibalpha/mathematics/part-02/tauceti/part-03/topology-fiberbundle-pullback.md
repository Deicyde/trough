---
declaration: module
origin: cited
lean: Bundle.Pullback.instSMul, Bundle.Pullback.instMulAction, Bundle.Pullback.smul_eq, Bundle.Pullback.range_lift, Bundle.Pullback.lift_injective, Bundle.Pullback.totalSpace_ext, Bundle.Pullback.continuous_iff, Bundle.Pullback.isInducing_lift_of_continuous_proj
statement: formalized
proof: formalized
---

# Pullbacks of fibre bundles

The module `PhyslibAlpha.Mathematics.TauCeti.Topology.FiberBundle.Pullback`, [PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean): 14 declarations, 14 with a docstring.

> Actions on the fibres, the canonical lift and the coordinate changes of a pullback bundle.

## i. Overview

> Four facts about Mathlib's pullback bundle `f *ᵖ E`, whose fibre over `x` is the fibre of `E` over
> `f x`, needed to pull back bundles with extra structure on their fibres or on their atlas.
>
> * The fibres of `f *ᵖ E` carry the scalar operations and monoid actions on the fibres of `E`
>   (`Bundle.Pullback.instSMul`, `Bundle.Pullback.instMulAction`), as Mathlib already does for
>   module structures. This is what makes the pullback of a principal bundle again carry a right
>   action on its fibres.
> * The coordinate change between the pullbacks `e.pullback f` and `e'.pullback f` of two
>   trivializations, over a point `x` with `f x` in the base set of `e`, is the coordinate change
>   between `e` and `e'` over `f x` (`Bundle.Trivialization.coordChange_pullback`). This transfers
>   regularity of the coordinate changes of `E` to those of `f *ᵖ E`.
> * The canonical lift `Bundle.Pullback.lift f : TotalSpace F (f *ᵖ E) → TotalSpace F E` has range
>   `(π F E) ⁻¹' Set.range f` and inherits injectivity, inducingness, and topological (or open /
>   closed) embedding properties from `f` (`Bundle.Pullback.isEmbedding_lift`). A point of the
>   total space of `f *ᵖ E` is determined by its projection and its lift
>   (`Bundle.Pullback.totalSpace_ext`).
> * A map into the total space of `f *ᵖ E` is continuous exactly when its projection and its lift to
>   the total space of `E` are (`Bundle.Pullback.continuous_iff`).

## ii. Key results

> - `Bundle.Pullback.instMulAction` : the fibres of a pullback carry the actions on the fibres of
>   the original bundle.
> - `Bundle.Pullback.isEmbedding_lift` : along an embedding, the canonical lift is an embedding.
> - `Bundle.Pullback.continuous_iff` : continuity of maps into the total space of a pullback.
> - `Bundle.Trivialization.coordChange_pullback` : coordinate changes of pulled back
>   trivializations.

## iv. References

> * Vendored from Tau Ceti, release `v4.36.0`, file `TauCeti/Topology/FiberBundle/Pullback.lean`,
>   https://github.com/TauCetiProject/TauCeti.

## A. Actions on the fibres of a pullback

**`Bundle.Pullback.instSMul`**, an instance, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L68).

> The fibres of a pullback bundle inherit scalar multiplication from the original fibres.

```lean
instance Bundle.Pullback.instSMul {M : Type*} {E : B → Type*}
    [i : ∀ b, SMul M (E b)] (f : B' → B) (x : B') : SMul M ((f *ᵖ E) x)
```

**`Bundle.Pullback.instMulAction`**, an instance, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L74).

> The fibres of a pullback bundle `f *ᵖ E` carry the actions on the fibres of `E`: the fibre over
> `x` is the fibre of `E` over `f x`.

```lean
instance Bundle.Pullback.instMulAction {M : Type*} [Monoid M] {E : B → Type*}
    [i : ∀ b, MulAction M (E b)] (f : B' → B) (x : B') : MulAction M ((f *ᵖ E) x)
```

**`Bundle.Pullback.smul_eq`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L80).

> Scalar multiplication on a fibre of a pullback bundle `f *ᵖ E` agrees with the scalar
> multiplication on the corresponding fibre of `E`.

```lean
lemma Bundle.Pullback.smul_eq {M : Type*} {E : B → Type*} [∀ b, SMul M (E b)] (f : B' → B)
    (x : B') (m : M) (v : (f *ᵖ E) x) :
    m • v = @HSMul.hSMul M (E (f x)) (E (f x)) _ m v
```

## B. The canonical lift

**`Bundle.Pullback.range_lift`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L94).

> The canonical lift from the pullback total space `f *ᵖ E` to `E` has image equal to the
> part of `E` lying over the range of `f`.

```lean
lemma Bundle.Pullback.range_lift (f : B' → B) :
    range (Pullback.lift (F := F) (E := E) f) = π F E ⁻¹' range f
```

**`Bundle.Pullback.lift_injective`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L106).

> If `f` is injective, the canonical lift `Pullback.lift f` on total spaces is injective.

```lean
lemma Bundle.Pullback.lift_injective {f : B' → B} (hf : Function.Injective f) :
    Function.Injective (Pullback.lift (F := F) (E := E) f)
```

**`Bundle.Pullback.totalSpace_ext`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L114).

> Two points of the total space of a pullback bundle are equal when they have the same base
> point and the same lift to the original total space.

```lean
lemma Bundle.Pullback.totalSpace_ext {f : B' → B} {z z' : TotalSpace F (f *ᵖ E)}
    (h : z.proj = z'.proj) (h' : Pullback.lift f z = Pullback.lift f z') : z = z'
```

**`Bundle.Pullback.continuous_iff`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L126).

> A map into the total space of a pullback bundle `f *ᵖ E` is continuous exactly when its
> projection to the new base and its lift to the total space of `E` are continuous.

```lean
lemma Bundle.Pullback.continuous_iff {Z : Type*} [TopologicalSpace Z] {f : B' → B}
    {g : Z → TotalSpace F (f *ᵖ E)} :
    Continuous g ↔ Continuous (fun z ↦ (g z).proj) ∧ Continuous (fun z ↦ Pullback.lift f (g z))
```

**`Bundle.Pullback.isInducing_lift_of_continuous_proj`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L133).

> If `f` is a topological inducing map and the projection `π F E` is continuous, then
> `Pullback.lift f` is a topological inducing map.

```lean
lemma Bundle.Pullback.isInducing_lift_of_continuous_proj {f : B' → B} (hf : IsInducing f)
    (hπ : Continuous (π F E)) :
    IsInducing (Pullback.lift (F := F) (E := E) f)
```

**`Bundle.Pullback.isInducing_lift`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L143).

> Along a topological inducing map `f`, the canonical lift `Pullback.lift f` of a fibre bundle
> is a topological inducing map.

```lean
lemma Bundle.Pullback.isInducing_lift {f : B' → B} (hf : IsInducing f) :
    IsInducing (Pullback.lift (F := F) (E := E) f)
```

**`Bundle.Pullback.isEmbedding_lift`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L149).

> Along a topological embedding `f`, the canonical lift `Pullback.lift f` of a fibre bundle is a
> topological embedding.

```lean
lemma Bundle.Pullback.isEmbedding_lift {f : B' → B} (hf : IsEmbedding f) :
    IsEmbedding (Pullback.lift (F := F) (E := E) f)
```

**`Bundle.Pullback.isClosedEmbedding_lift`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L155).

> Along a closed embedding `f`, the canonical lift `Pullback.lift f` of a fibre bundle is a
> closed embedding.

```lean
lemma Bundle.Pullback.isClosedEmbedding_lift {f : B' → B} (hf : IsClosedEmbedding f) :
    IsClosedEmbedding (Pullback.lift (F := F) (E := E) f)
```

**`Bundle.Pullback.isOpenEmbedding_lift`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L163).

> Along an open embedding `f`, the canonical lift `Pullback.lift f` of a fibre bundle is an open
> embedding.

```lean
lemma Bundle.Pullback.isOpenEmbedding_lift {f : B' → B} (hf : IsOpenEmbedding f) :
    IsOpenEmbedding (Pullback.lift (F := F) (E := E) f)
```

## C. Trivializations of a pullback

**`Bundle.Pullback.trivializationAt_snd`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L179).

> The fibre coordinate in a pullback chart is the original chart's fibre coordinate at the
> canonical lift.

```lean
lemma Bundle.Pullback.trivializationAt_snd [∀ b, TopologicalSpace (E b)] [FiberBundle F E]
    (f : K) (x₀ : B') (z : TotalSpace F ((f : B' → B) *ᵖ E)) :
    (trivializationAt F ((f : B' → B) *ᵖ E) x₀ z).2 =
      (trivializationAt F E (f x₀) (Pullback.lift f z)).2
```

**`Bundle.Trivialization.coordChange_pullback`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean#L189).

> The coordinate change between the pullbacks of two trivializations, over a point `x` whose
> image `f x` lies in the base set of the first, is the coordinate change between the
> trivializations over `f x`.

```lean
lemma Bundle.Trivialization.coordChange_pullback (e e' : Trivialization F (π F E)) (f : K)
    {x : B'} (hx : f x ∈ e.baseSet) (v : F) :
    (e.pullback f).coordChange (e'.pullback f) x v = e.coordChange e' (f x) v
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Pullback.lean)
