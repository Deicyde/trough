---
catalog: module
lean: Cslib.RelationAlgebra.Representation, Cslib.RelationAlgebra.Representation.single, Cslib.RelationAlgebra.Representation.eval_comp_single, Cslib.RelationAlgebra.Representable, Cslib.RelationAlgebra.representable_iff_forall_exists_map_ne_bot, Cslib.RelationAlgebra.representable_iff_forall_map_eq_bot, Cslib.RelationAlgebra.Representable.exists_hom, Cslib.RelationAlgebra.IsSimple.representable_of_hom, Cslib.RelationAlgebra.IsSimple.representable_iff, Cslib.RelationAlgebra.IsIntegral.representable_iff, Cslib.RelationAlgebra.Representation.compInjective, Cslib.RelationAlgebra.Representation.compEquiv, Cslib.RelationAlgebra.Representable.of_injective, Cslib.RelationAlgebra.Representable.of_equiv, Cslib.RelationAlgebraEquiv.representable_iff, Cslib.RelationAlgebraHom.pairwise_of_finite_cover, Cslib.RelationAlgebraHom.finite_of_finite_cover, Cslib.RelationAlgebra.Representable.finite_of_finite_cover
statement: formalized
proof: formalized
---

# Representable relation algebras

`Cslib.Foundations.RelationAlgebra.Representation`, in [Cslib/Foundations/RelationAlgebra/Representation.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean), by Chris Henson.

> One of the primary notions of interest in the study of relation algebras is the notion of
> *representation* by a relation algebra of concrete relations.
>
> Recall Stone's representation for Boolean algebras which (at a low level of
> generality) states that every Boolean algebra has an isomorphism into a particular "field of sets".
> Tarski's hope was that an analogous property would hold for abstract relation algebras, with the
> isomorphism desired being into a relation algebra of concrete relations. This turns out to be false,
> with the classification and conditions for the representation of a relation algebra thus being a
> matter of much interest.
>
> ## References
>
> * [S. Givant, *Advanced Topics in Relation Algebras*][Givant2017b], Sections 18.3 and 18.5
> * [R. D. Maddux, *Nonfinite axiomatizability results for cylindric and relation
>   algebras*][Maddux1989]
> * [R. Hirsch and I. Hodkinson, *Strongly representable atom structures of relation
>   algebras*][HirschHodkinson2002], proof of Theorem 10, p. 1826

`Cslib.RelationAlgebra.Representation` (structure, [line 46](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L46))

> A representation of a relation algebra is an injective morphism into a product of relations.

```lean
structure Representation where
  /-- A `RelationAlgebraHom` into a product of relations. -/
  hom : RelationAlgebraHom α (∀ i, SetRel (β i) (β i))
  injective : Function.Injective hom
```

`Cslib.RelationAlgebra.Representation.single` (definition, [line 52](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L52))

> An injective morphism into a single full relation algebra as a representation.

```lean
def Representation.single {X : Type*} (f : RelationAlgebraHom α (SetRel X X))
    (hf : Function.Injective f) : Representation α PUnit (fun _ => X)
```

`Cslib.RelationAlgebra.Representation.eval_comp_single` (theorem, [line 58](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L58))

```lean
theorem Representation.eval_comp_single {X : Type*} (f : RelationAlgebraHom α (SetRel X X))
    (hf : Function.Injective f) :
    (RelationAlgebraHom.eval _ PUnit.unit).comp (Representation.single f hf).hom = f
```

`Cslib.RelationAlgebra.Representable` (definition, [line 64](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L64))

> A relation algebra is representable if a `Representation` exists.

```lean
def Representable : Prop
```

`Cslib.RelationAlgebra.representable_iff_forall_exists_map_ne_bot` (theorem, [line 66](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L66))

```lean
theorem representable_iff_forall_exists_map_ne_bot :
    Representable α ↔ ∀ a : α, a ≠ ⊥ →
      ∃ (X : Type u₁) (f : RelationAlgebraHom α (SetRel X X)), f a ≠ ⊥
```

`Cslib.RelationAlgebra.representable_iff_forall_map_eq_bot` (theorem, [line 79](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L79))

```lean
theorem representable_iff_forall_map_eq_bot :
    Representable α ↔
      ∀ a : α, (∀ (X : Type u₁) (f : RelationAlgebraHom α (SetRel X X)), f a = ⊥) → a = ⊥
```

`Cslib.RelationAlgebra.Representable.exists_hom` (theorem, [line 84](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L84))

```lean
theorem Representable.exists_hom [Nontrivial α] (hr : Representable α) :
    ∃ X : Type u₁, Nonempty X ∧ Nonempty (RelationAlgebraHom α (SetRel X X))
```

`Cslib.RelationAlgebra.IsSimple.representable_of_hom` (theorem, [line 90](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L90))

```lean
theorem IsSimple.representable_of_hom [IsSimple α] {X : Type u₁} [Nonempty X]
    (f : RelationAlgebraHom α (SetRel X X)) : Representable α
```

`Cslib.RelationAlgebra.IsSimple.representable_iff` (theorem, [line 96](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L96))

> A simple relation algebra is representable if and only if it admits a homomorphism
> into a full relation algebra on a nonempty set.

```lean
theorem IsSimple.representable_iff [IsSimple α] :
    Representable α ↔ ∃ X : Type u₁, Nonempty X ∧ Nonempty (RelationAlgebraHom α (SetRel X X))
```

`Cslib.RelationAlgebra.IsIntegral.representable_iff` (theorem, [line 100](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L100))

```lean
theorem IsIntegral.representable_iff [IsIntegral α] :
    Representable α ↔ ∃ X : Type u₁, Nonempty X ∧ Nonempty (RelationAlgebraHom α (SetRel X X))
```

`Cslib.RelationAlgebra.Representation.compInjective` (definition, [line 105](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L105))

> Representations can be precomposed with injective homomorphisms.

```lean
def Representation.compInjective (r : Representation α₂ ι β) (f : RelationAlgebraHom α₁ α₂)
    (hf : Function.Injective f) : Representation α₁ ι β
```

`Cslib.RelationAlgebra.Representation.compEquiv` (definition, [line 111](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L111))

> Representations can be precomposed with equivalences.

```lean
def Representation.compEquiv (r : Representation α₂ ι β) (e : RelationAlgebraEquiv α₁ α₂) :
    Representation α₁ ι β
```

`Cslib.RelationAlgebra.Representable.of_injective` (theorem, [line 115](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L115))

> A relation algebra that embeds into a representable relation algebra is representable.

```lean
theorem Representable.of_injective (f : RelationAlgebraHom α α₁) (hf : Function.Injective f)
    (h : Representable α₁) : Representable α
```

`Cslib.RelationAlgebra.Representable.of_equiv` (theorem, [line 121](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L121))

> Representability is preserved by equivalence.

```lean
theorem Representable.of_equiv (e : RelationAlgebraEquiv α α₁) (h : Representable α₁) :
    Representable α
```

`Cslib.RelationAlgebraEquiv.representable_iff` (theorem, [line 125](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L125))

```lean
theorem _root_.Cslib.RelationAlgebraEquiv.representable_iff (e : RelationAlgebraEquiv α α₁) :
    Representable α ↔ Representable α₁
```

`Cslib.RelationAlgebraHom.pairwise_of_finite_cover` (theorem, [line 135](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L135))

> If `1ᶜ ≤ Finset.univ.sup B`, every ordered pair `(x, y)` of distinct points in `X`
> has at least one color `b : C`, meaning `(x, y) ∈ f (B b)`.

```lean
theorem _root_.Cslib.RelationAlgebraHom.pairwise_of_finite_cover
    (f : RelationAlgebraHom α (SetRel X X)) (B : C → α) (cover : 1ᶜ ≤ Finset.univ.sup B) :
    Pairwise fun x y ↦ ∃ b, (x, y) ∈ f (B b)
```

`Cslib.RelationAlgebraHom.finite_of_finite_cover` (theorem, [line 144](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L144))

> If finitely many colors cover all ordered pairs of distinct points without
> a monochromatic triangle, then `X` is finite.

```lean
theorem _root_.Cslib.RelationAlgebraHom.finite_of_finite_cover
    (f : RelationAlgebraHom α (SetRel X X)) (B : C → α)
    (cover : 1ᶜ ≤ Finset.univ.sup B) (avoid : ∀ b, Disjoint (B b * B b) (B b)) : Finite X
```

`Cslib.RelationAlgebra.Representable.finite_of_finite_cover` (theorem, [line 155](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean#L155))

> A simple representable relation algebra is finite if finitely many colors
> cover all ordered pairs of distinct points without a monochromatic triangle.

```lean
theorem Representable.finite_of_finite_cover [IsSimple α] (hr : Representable α) (B : C → α)
    (cover : 1ᶜ ≤ Finset.univ.sup B) (avoid : ∀ b, Disjoint (B b * B b) (B b)) : Finite α
```

## Depends on

- [Products of relation algebras](pi.md)

## Proof depends on

- [Ramsey theorem for infinite graphs](../combinatorics/infinitegraphramsey.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/Representation.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Representation.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.Representation.json)
