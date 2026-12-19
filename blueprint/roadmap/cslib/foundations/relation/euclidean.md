---
catalog: module
lean: Relation.refl_serial, Relation.RightEuclidean.reflOn_cod, Relation.RightEuclidean.leftEuclidean_swap, Relation.RightEuclidean.trichotomous_trans, Relation.RightEuclidean.antisymm_rightUnique, Relation.RightEuclidean.rightUnique_antisymm, Relation.RightEuclidean.rightUnique_trans, Relation.RightEuclidean.rightTotal_equiv, Relation.RightEuclidean.leftTotal_rightUnique_trans, Relation.RightEuclidean.trichotomous_antisymm_finite, Relation.RightEuclidean.trichotomous_antisymm_card, Relation.RightEuclidean.cod_subset_dom, Relation.RightEuclidean.rightTotal_cod, Relation.RightEuclidean.equiv_cod, Relation.LeftEuclidean.reflOn_dom, Relation.LeftEuclidean.rightEuclidean_swap, Relation.LeftEuclidean.trichotomous_trans, Relation.LeftEuclidean.antisymm_leftUnique, Relation.LeftEuclidean.leftUnique_antisymm, Relation.LeftEuclidean.leftUnique_trans, Relation.LeftEuclidean.leftTotal_equiv, Relation.LeftEuclidean.rightTotal_leftUnique_trans, Relation.LeftEuclidean.trichotomous_antisymm_finite, Relation.LeftEuclidean.trichotomous_antisymm_card, Relation.LeftEuclidean.dom_subset_cod, Relation.LeftEuclidean.leftTotal_dom, Relation.LeftEuclidean.equiv_dom, Relation.symm_leftEuclidean_iff_rightEuclidean, Relation.symm_leftEuclidean_iff_trans, Relation.symm_rightEuclidean_iff_trans, Relation.leftEuclidean_rightEuclidean_dom_cod_eq, Relation.dom_cod_leftEuclidean, Relation.dom_cod_rightEuclidean, Relation.leftEuclidean_rightEuclidean_iff_dom_cod
statement: formalized
proof: formalized
---

# Relations: Euclidean Relations

`Cslib.Foundations.Relation.Euclidean`, in [Cslib/Foundations/Relation/Euclidean.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean), by Fabrizio Montesi, Thomas Waring, Chris Henson.

> This module proves basic properties about left and right Euclidean relations, which are use
> in modal logic.
>
> …
>
> ## References
>
> * [*Simple Laws about Nonprominent Properties of Binary Relations*][Burghardt2018]

`Relation.refl_serial` (lemma, [line 45](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L45))

```lean
lemma refl_serial (r : α → α → Prop) (h : Std.Refl r) : Serial r
```

`Relation.RightEuclidean.reflOn_cod` (theorem, [line 55](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L55))

> A `RightEuclidean` relation is reflexive on its codomain

```lean
theorem reflOn_cod : (cod r).ReflOn r
```

`Relation.RightEuclidean.leftEuclidean_swap` (theorem, [line 58](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L58))

> The converse of a `RightEuclidean` relation is `LeftEuclidean`

```lean
theorem leftEuclidean_swap : LeftEuclidean (fun a b => r b a)
```

`Relation.RightEuclidean.trichotomous_trans` (theorem, [line 64](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L64))

```lean
theorem trichotomous_trans [Std.Trichotomous r] : IsTrans α r
```

`Relation.RightEuclidean.antisymm_rightUnique` (theorem, [line 71](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L71))

```lean
theorem antisymm_rightUnique [Std.Antisymm r] : Relator.RightUnique r
```

`Relation.RightEuclidean.rightUnique_antisymm` (theorem, [line 75](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L75))

```lean
theorem rightUnique_antisymm (h : Relator.RightUnique r) : Std.Antisymm r
```

`Relation.RightEuclidean.rightUnique_trans` (theorem, [line 78](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L78))

```lean
theorem rightUnique_trans (h : Relator.RightUnique r) : IsTrans α r
```

`Relation.RightEuclidean.rightTotal_equiv` (theorem, [line 83](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L83))

```lean
theorem rightTotal_equiv (h : Relator.RightTotal r) : IsEquiv α r
```

`Relation.RightEuclidean.leftTotal_rightUnique_trans` (theorem, [line 88](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L88))

```lean
theorem leftTotal_rightUnique_trans (h₁ : LeftTotal r) (h₂ : RightUnique r) [IsTrans α r] :
    RightEuclidean r
```

`Relation.RightEuclidean.trichotomous_antisymm_finite` (theorem, [line 107](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L107))

```lean
theorem trichotomous_antisymm_finite [Std.Trichotomous r] [Std.Antisymm r] : Finite α
```

`Relation.RightEuclidean.trichotomous_antisymm_card` (theorem, [line 115](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L115))

```lean
theorem trichotomous_antisymm_card [Std.Trichotomous r] [Std.Antisymm r] [Fintype α] :
    Fintype.card α ≤ 2
```

`Relation.RightEuclidean.cod_subset_dom` (theorem, [line 122](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L122))

```lean
theorem cod_subset_dom : cod r ⊆ dom r
```

`Relation.RightEuclidean.rightTotal_cod` (theorem, [line 124](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L124))

```lean
theorem rightTotal_cod : Relator.RightTotal (α := cod r) (β := cod r) r
```

`Relation.RightEuclidean.equiv_cod` (theorem, [line 127](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L127))

```lean
theorem equiv_cod : IsEquiv (cod r) r
```

`Relation.LeftEuclidean.reflOn_dom` (theorem, [line 136](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L136))

> A `LeftEuclidean` relation is reflexive on its domain

```lean
theorem reflOn_dom : (dom r).ReflOn r
```

`Relation.LeftEuclidean.rightEuclidean_swap` (theorem, [line 140](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L140))

> The converse of a `LeftEuclidean` relation is `RightEuclidean`

```lean
theorem rightEuclidean_swap : RightEuclidean (fun a b => r b a)
```

`Relation.LeftEuclidean.trichotomous_trans` (theorem, [line 146](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L146))

```lean
theorem trichotomous_trans [Std.Trichotomous r] : IsTrans α r
```

`Relation.LeftEuclidean.antisymm_leftUnique` (theorem, [line 153](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L153))

```lean
theorem antisymm_leftUnique [Std.Antisymm r] : Relator.LeftUnique r
```

`Relation.LeftEuclidean.leftUnique_antisymm` (theorem, [line 157](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L157))

```lean
theorem leftUnique_antisymm (h : Relator.LeftUnique r) : Std.Antisymm r
```

`Relation.LeftEuclidean.leftUnique_trans` (theorem, [line 160](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L160))

```lean
theorem leftUnique_trans (h : Relator.LeftUnique r) : IsTrans α r
```

`Relation.LeftEuclidean.leftTotal_equiv` (theorem, [line 165](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L165))

```lean
theorem leftTotal_equiv (h : Relator.LeftTotal r) : IsEquiv α r
```

`Relation.LeftEuclidean.rightTotal_leftUnique_trans` (theorem, [line 170](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L170))

```lean
theorem rightTotal_leftUnique_trans (h₁ : RightTotal r) (h₂ : LeftUnique r) [IsTrans α r] :
    LeftEuclidean r
```

`Relation.LeftEuclidean.trichotomous_antisymm_finite` (theorem, [line 178](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L178))

```lean
theorem trichotomous_antisymm_finite [Std.Trichotomous r] [Std.Antisymm r] : Finite α
```

`Relation.LeftEuclidean.trichotomous_antisymm_card` (theorem, [line 181](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L181))

```lean
theorem trichotomous_antisymm_card [Std.Trichotomous r] [Std.Antisymm r] [Fintype α] :
    Fintype.card α ≤ 2
```

`Relation.LeftEuclidean.dom_subset_cod` (theorem, [line 185](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L185))

```lean
theorem dom_subset_cod : dom r ⊆ cod r
```

`Relation.LeftEuclidean.leftTotal_dom` (theorem, [line 187](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L187))

```lean
theorem leftTotal_dom : Relator.LeftTotal (α := dom r) (β := dom r) r
```

`Relation.LeftEuclidean.equiv_dom` (theorem, [line 190](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L190))

```lean
theorem equiv_dom : IsEquiv (dom r) r
```

`Relation.symm_leftEuclidean_iff_rightEuclidean` (theorem, [line 206](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L206))

> For a symmetric relation, `LeftEuclidean` and `RightEuclidean` are equivalent.

```lean
theorem symm_leftEuclidean_iff_rightEuclidean : LeftEuclidean r ↔ RightEuclidean r
```

`Relation.symm_leftEuclidean_iff_trans` (theorem, [line 210](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L210))

> For a symmetric relation, `LeftEuclidean` and transitivity are equivalent.

```lean
theorem symm_leftEuclidean_iff_trans : LeftEuclidean r ↔  IsTrans α r
```

`Relation.symm_rightEuclidean_iff_trans` (theorem, [line 214](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L214))

> For a symmetric relation, `RightEuclidean` and transitivity are equivalent.

```lean
theorem symm_rightEuclidean_iff_trans : RightEuclidean r ↔ IsTrans α r
```

`Relation.leftEuclidean_rightEuclidean_dom_cod_eq` (theorem, [line 219](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L219))

```lean
theorem leftEuclidean_rightEuclidean_dom_cod_eq [LeftEuclidean r] [RightEuclidean r] :
    dom r = cod r
```

`Relation.dom_cod_leftEuclidean` (theorem, [line 225](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L225))

```lean
theorem dom_cod_leftEuclidean (eq : dom r = cod r) [equiv_dom : IsEquiv (dom r) r] :
    LeftEuclidean r
```

`Relation.dom_cod_rightEuclidean` (lemma, [line 231](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L231))

```lean
lemma dom_cod_rightEuclidean (eq : dom r = cod r) [equiv_dom : IsEquiv (dom r) r] :
    RightEuclidean r
```

`Relation.leftEuclidean_rightEuclidean_iff_dom_cod` (theorem, [line 239](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean#L239))

> A relation is both left and right Euclidean if and only if the relation is an equivalence on
> coinciding domain and codomain.

```lean
theorem leftEuclidean_rightEuclidean_iff_dom_cod :
    LeftEuclidean r ∧ RightEuclidean r ↔ dom r = cod r ∧ IsEquiv (dom r) r
```

## Depends on

- [Relations: Definitions](defs.md)

## Proof depends on

- [Relations: Properties on set restrictions](restriction.md)

## Sources

- [Cslib/Foundations/Relation/Euclidean.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Euclidean.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Relation.Euclidean.json)
