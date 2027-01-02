---
catalog: module
lean: Cslib.RelationAlgebra, Cslib.CompleteRelationAlgebra, Cslib.CompleteAtomicRelationAlgebra, Cslib.RelationAlgebra.ofTarski, Cslib.RelationAlgebra.star_mono, Cslib.RelationAlgebra.starOrderIso, Cslib.RelationAlgebra.star_bot, Cslib.RelationAlgebra.star_top, Cslib.RelationAlgebra.star_le_star_iff, Cslib.RelationAlgebra.star_lt_star_iff, Cslib.RelationAlgebra.le_star_iff, Cslib.RelationAlgebra.star_inf, Cslib.RelationAlgebra.star_compl, Cslib.RelationAlgebra.star_sdiff, Cslib.RelationAlgebra.star_sSup, Cslib.RelationAlgebra.mul_sup, Cslib.RelationAlgebra.inf_mul_le, Cslib.RelationAlgebra.mul_inf_le, Cslib.RelationAlgebra.isAtom_star_iff, Cslib.RelationAlgebra.left_modular, Cslib.RelationAlgebra.right_modular, Cslib.RelationAlgebra.le_mul_star_mul, Cslib.RelationAlgebra.mul_le_compl_right, Cslib.RelationAlgebra.mul_le_compl_left, Cslib.RelationAlgebra.mul_le_compl_star_tfae, Cslib.RelationAlgebra.leftMulResidual_eq, Cslib.RelationAlgebra.rightMulResidual_eq, Cslib.RelationAlgebra.star_leftMulResidual, Cslib.RelationAlgebra.star_rightMulResidual, Cslib.RelationAlgebra.inf_star_mul_ne_bot, Cslib.RelationAlgebra.atom_cycle_left, Cslib.RelationAlgebra.atom_cycle_left_iff, Cslib.RelationAlgebra.exists_atom_le_mul_right, Cslib.RelationAlgebra.exists_atom_le_mul_left, Cslib.RelationAlgebra.IsSimple, Cslib.RelationAlgebra.IsIntegral, Cslib.RelationAlgebra.IsIntegral.one_ne_bot, Cslib.RelationAlgebra.IsIntegral.nontrivial, Cslib.RelationAlgebra.IsIntegral.isSimple, Cslib.RelationAlgebra.one_eq_bot_iff, Cslib.RelationAlgebra.identityAtoms, Cslib.RelationAlgebra.symmetricDiversityAtoms, Cslib.RelationAlgebra.nonsymmetricDiversityAtoms, IsAtom.le_compl_iff, Cslib.RelationAlgebra.le_compl_one_of_mem_nonsymmetricDiversityAtoms, Cslib.RelationAlgebra.disjoint_identityAtoms_symmetricDiversityAtoms, Cslib.RelationAlgebra.disjoint_identityAtoms_nonsymmetricDiversityAtoms, Cslib.RelationAlgebra.disjoint_symmetricDiversityAtoms_nonsymmetricDiversityAtoms, Cslib.RelationAlgebra.setOf_isAtom_eq, Cslib.RelationAlgebra.identityAtoms_eq_of_isIntegral, Cslib.RelationAlgebra.even_ncard_nonsymmetricDiversityAtoms, Cslib.RelationAlgebra.ncard_setOf_isAtom, Cslib.RelationAlgebra.ncard_setOf_isAtom_of_isIntegral, SetRel.mul_eq_comp, SetRel.one_eq_id, SetRel.star_eq_inv, SetRel.mem_mul, SetRel.mem_one, SetRel.mem_star, SetRel.mem_leftMulResidual, SetRel.mem_rightMulResidual
statement: formalized
proof: formalized
---

# Relation algebras

`Cslib.Foundations.RelationAlgebra.Basic`, in [Cslib/Foundations/RelationAlgebra/Basic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean), by Chris Henson.

> A relation algebra in the sense of Tarski (not to be confused with a relational algebra) is an
> extension of Boolean algebras that are designed to form an algebraic analysis of relations,
> `α → α → Prop` in Lean. They have applications in computer science such as the theory of constraint
> satisfaction as well as mathematical connections such as combinatorics.
>
> ## References
>
> * [R. Maddux, *Relation Algebras*][Maddux2006]
> * [S. Givant, *Advanced Topics in Relation Algebras*][Givant2017b], Section 18.4

`Cslib.RelationAlgebra` (class, [line 39](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L39))

> The class of relation algebras. Note the notational differences from the literature. In addition
> to inheriting Mathlib's notations for Boolean algebras, `star` is used for converse, and the monoid
> reduct for composition uses multiplicative notation.

```lean
class RelationAlgebra (α : Type*) extends BooleanAlgebra α, Monoid α, StarMul α where
  sup_mul (a b c : α) : (a ⊔ b) * c = a * c ⊔ b * c
  star_sup (a b : α) : star (a ⊔ b) = star a ⊔ star b
  tarski (a b : α) : star a * (a * b)ᶜ ≤ bᶜ
```

`Cslib.CompleteRelationAlgebra` (class, [line 48](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L48))

> The relation algebra of a complete Boolean algebra.

```lean
class CompleteRelationAlgebra (α : Type*) extends RelationAlgebra α, CompleteBooleanAlgebra α
```

`Cslib.CompleteAtomicRelationAlgebra` (class, [line 51](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L51))

> The relation algebra of a complete and atomic Boolean algebra.

```lean
class CompleteAtomicRelationAlgebra (α : Type*) extends CompleteRelationAlgebra α,
    CompleteAtomicBooleanAlgebra α
```

`Cslib.RelationAlgebra.ofTarski` (definition, [line 58](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L58))

> A `RelationAlgebra` can be constructed using Tarski's original ten axioms.

```lean
def ofTarski {α : Type*} [Max α] [Compl α] [Mul α] [One α] [Star α]
    (sup_comm : ∀ a b : α, a ⊔ b = b ⊔ a)
    (sup_assoc : ∀ a b c : α, (a ⊔ b) ⊔ c = a ⊔ (b ⊔ c))
    (huntington : ∀ a b : α, (aᶜ ⊔ b)ᶜ ⊔ (aᶜ ⊔ bᶜ)ᶜ = a)
    (mul_assoc : ∀ a b c : α, (a * b) * c = a * (b * c))
    (mul_one : ∀ a : α, a * 1 = a)
    (star_involutive : ∀ a : α, star (star a) = a)
    (star_mul : ∀ a b : α, star (a * b) = star b * star a)
    (sup_mul : ∀ a b c : α, (a ⊔ b) * c = a * c ⊔ b * c)
    (star_sup : ∀ a b : α, star (a ⊔ b) = star a ⊔ star b)
    (tarski : ∀ a b : α, star a * (a * b)ᶜ ⊔ bᶜ = bᶜ) : RelationAlgebra α
```

`Cslib.RelationAlgebra.star_mono` (theorem, [line 91](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L91))

```lean
theorem star_mono : Monotone (star : α → α)
```

`Cslib.RelationAlgebra.starOrderIso` (definition, [line 97](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L97))

> Converse as an automorphism of a relation algebra.

```lean
def starOrderIso : α ≃o α
```

`Cslib.RelationAlgebra.star_bot` (theorem, [line 100](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L100))

```lean
theorem star_bot : star (⊥ : α) = ⊥
```

`Cslib.RelationAlgebra.star_top` (theorem, [line 103](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L103))

```lean
theorem star_top : star (⊤ : α) = ⊤
```

`Cslib.RelationAlgebra.star_le_star_iff` (theorem, [line 106](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L106))

```lean
theorem star_le_star_iff {a b : α} : star a ≤ star b ↔ a ≤ b
```

`Cslib.RelationAlgebra.star_lt_star_iff` (theorem, [line 109](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L109))

```lean
theorem star_lt_star_iff {a b : α} : star a < star b ↔ a < b
```

`Cslib.RelationAlgebra.le_star_iff` (theorem, [line 112](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L112))

```lean
theorem le_star_iff {a b : α} : a ≤ star b ↔ star a ≤ b
```

`Cslib.RelationAlgebra.star_inf` (theorem, [line 115](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L115))

```lean
theorem star_inf (a b : α) : star (a ⊓ b) = star a ⊓ star b
```

`Cslib.RelationAlgebra.star_compl` (theorem, [line 118](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L118))

```lean
theorem star_compl (a : α) : star aᶜ = (star a)ᶜ
```

`Cslib.RelationAlgebra.star_sdiff` (theorem, [line 122](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L122))

```lean
theorem star_sdiff (a b : α) : star (a \ b) = star a \ star b
```

`Cslib.RelationAlgebra.star_sSup` (theorem, [line 126](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L126))

```lean
theorem star_sSup {α : Type*} [CompleteRelationAlgebra α] (s : Set α) :
    star (sSup s) = ⨆ a ∈ s, star a
```

`Cslib.RelationAlgebra.mul_sup` (theorem, [line 129](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L129))

```lean
theorem mul_sup (a b c : α) : a * (b ⊔ c) = a * b ⊔ a * c
```

`Cslib.RelationAlgebra.inf_mul_le` (theorem, [line 139](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L139))

```lean
theorem inf_mul_le (a b c : α) : (a ⊓ b) * c ≤ a * c ⊓ b * c
```

`Cslib.RelationAlgebra.mul_inf_le` (theorem, [line 143](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L143))

```lean
theorem mul_inf_le (a b c : α) : a * (b ⊓ c) ≤ a * b ⊓ a * c
```

`Cslib.RelationAlgebra.isAtom_star_iff` (theorem, [line 148](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L148))

```lean
theorem isAtom_star_iff {a : α} : IsAtom (star a) ↔ IsAtom a
```

`Cslib.RelationAlgebra.left_modular` (theorem, [line 151](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L151))

```lean
theorem left_modular (a b c : α) : a * b ⊓ c ≤ a * (b ⊓ star a * c)
```

`Cslib.RelationAlgebra.right_modular` (theorem, [line 160](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L160))

```lean
theorem right_modular (a b c : α) : a * b ⊓ c ≤ (a ⊓ c * star b) * b
```

`Cslib.RelationAlgebra.le_mul_star_mul` (lemma, [line 164](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L164))

```lean
lemma le_mul_star_mul (a : α) : a ≤ a * star a * a
```

`Cslib.RelationAlgebra.mul_le_compl_right` (theorem, [line 169](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L169))

```lean
theorem mul_le_compl_right (a b c : α) : a * b ≤ cᶜ ↔ star a * c ≤ bᶜ
```

`Cslib.RelationAlgebra.mul_le_compl_left` (theorem, [line 174](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L174))

```lean
theorem mul_le_compl_left (a b c : α) : a * b ≤ cᶜ ↔ c * star b ≤ aᶜ
```

`Cslib.RelationAlgebra.mul_le_compl_star_tfae` (theorem, [line 178](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L178))

```lean
theorem mul_le_compl_star_tfae {a b c : α} :
    [a * b ≤ (star c)ᶜ, b * c ≤ (star a)ᶜ, c * a ≤ (star b)ᶜ].TFAE
```

`Cslib.RelationAlgebra.leftMulResidual_eq` (lemma, [line 194](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L194))

```lean
lemma leftMulResidual_eq {a b : α} : a ⇨ₗ b = (bᶜ * star a)ᶜ
```

`Cslib.RelationAlgebra.rightMulResidual_eq` (lemma, [line 196](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L196))

```lean
lemma rightMulResidual_eq {a b : α} : a ⇨ᵣ b = (star a * bᶜ)ᶜ
```

`Cslib.RelationAlgebra.star_leftMulResidual` (theorem, [line 199](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L199))

```lean
theorem star_leftMulResidual {a b : α} : star (a ⇨ₗ b) = star a ⇨ᵣ star b
```

`Cslib.RelationAlgebra.star_rightMulResidual` (theorem, [line 203](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L203))

```lean
theorem star_rightMulResidual {a b : α} : star (a ⇨ᵣ b) = star a ⇨ₗ star b
```

`Cslib.RelationAlgebra.inf_star_mul_ne_bot` (theorem, [line 207](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L207))

> If a nonzero element lies below a product, the right factor meets its converse image.

```lean
theorem inf_star_mul_ne_bot {r s p : α} (hp : p ≠ ⊥) (h : p ≤ r * s) : s ⊓ star r * p ≠ ⊥
```

`Cslib.RelationAlgebra.atom_cycle_left` (theorem, [line 210](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L210))

```lean
theorem atom_cycle_left {r s p : α} (hs : IsAtom s) (hp : p ≠ ⊥) (h : p ≤ r * s) :
    s ≤ star r * p
```

`Cslib.RelationAlgebra.atom_cycle_left_iff` (theorem, [line 215](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L215))

> For atoms, the cycle law is an equivalence.

```lean
theorem atom_cycle_left_iff {r s p : α} (hs : IsAtom s) (hp : IsAtom p) :
    p ≤ r * s ↔ s ≤ star r * p
```

`Cslib.RelationAlgebra.exists_atom_le_mul_right` (theorem, [line 220](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L220))

> If an atom lies below a product, its right factor can be replaced by an atom below it.

```lean
theorem exists_atom_le_mul_right [IsAtomic α] {a b p : α} (hp : IsAtom p) (h : p ≤ a * b) :
    ∃ s, IsAtom s ∧ s ≤ b ∧ p ≤ a * s
```

`Cslib.RelationAlgebra.exists_atom_le_mul_left` (theorem, [line 227](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L227))

> If an atom lies below a product, its left factor can be replaced by an atom below it.

```lean
theorem exists_atom_le_mul_left [IsAtomic α] {a b p : α} (hp : IsAtom p) (h : p ≤ a * b) :
    ∃ r, IsAtom r ∧ r ≤ a ∧ p ≤ r * b
```

`Cslib.RelationAlgebra.IsSimple` (class, [line 237](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L237))

> Simple relation algebras are those that cannot be simplified any further by taking quotients. We
> give here an equivalent universal formulation.

```lean
class IsSimple (α : Type*) [RelationAlgebra α] : Prop extends Nontrivial α where
  top_mul_mul_top {a : α} : a ≠ ⊥ → ⊤ * a * ⊤ = ⊤
```

`Cslib.RelationAlgebra.IsIntegral` (class, [line 244](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L244))

> A relation algebra is *integral* when its identity is an atom.

```lean
class IsIntegral (α : Type*) [RelationAlgebra α] : Prop where
  isAtom_one : IsAtom (1 : α)
```

`Cslib.RelationAlgebra.IsIntegral.one_ne_bot` (lemma, [line 247](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L247))

```lean
lemma IsIntegral.one_ne_bot [IsIntegral α] : (1 : α) ≠ ⊥
```

`Cslib.RelationAlgebra.IsIntegral.nontrivial` (instance, [line 250](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L250))

```lean
instance (priority := 100) IsIntegral.nontrivial [IsIntegral α] : Nontrivial α
```

`Cslib.RelationAlgebra.IsIntegral.isSimple` (instance, [line 253](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L253))

```lean
instance (priority := 100) IsIntegral.isSimple [IsIntegral α] : IsSimple α
```

`Cslib.RelationAlgebra.one_eq_bot_iff` (lemma, [line 260](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L260))

```lean
lemma one_eq_bot_iff (α : Type*) [RelationAlgebra α] : (1 : α) = ⊥ ↔ Subsingleton α
```

`Cslib.RelationAlgebra.identityAtoms` (definition, [line 266](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L266))

> The set of identity atoms.

```lean
def identityAtoms (α : Type*) [RelationAlgebra α] : Set α
```

`Cslib.RelationAlgebra.symmetricDiversityAtoms` (definition, [line 269](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L269))

> The set of symmetric diversity atoms, those below the complement of identity.

```lean
def symmetricDiversityAtoms (α : Type*) [RelationAlgebra α] : Set α
```

`Cslib.RelationAlgebra.nonsymmetricDiversityAtoms` (definition, [line 274](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L274))

> The set of nonsymmetric diversity atoms. The diversity condition follows from
> `le_compl_one_of_mem_nonsymmetricDiversityAtoms`.

```lean
def nonsymmetricDiversityAtoms (α : Type*) [RelationAlgebra α] : Set α
```

`IsAtom.le_compl_iff` (theorem, [line 277](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L277))

```lean
theorem _root_.IsAtom.le_compl_iff {α : Type*} [HeytingAlgebra α] {a b : α} (ha : IsAtom a) :
    a ≤ bᶜ ↔ ¬a ≤ b
```

`Cslib.RelationAlgebra.le_compl_one_of_mem_nonsymmetricDiversityAtoms` (theorem, [line 282](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L282))

> Every nonsymmetric atom lies below the complement of identity.

```lean
theorem le_compl_one_of_mem_nonsymmetricDiversityAtoms {a : α}
    (h : a ∈ nonsymmetricDiversityAtoms α) : a ≤ 1ᶜ
```

`Cslib.RelationAlgebra.disjoint_identityAtoms_symmetricDiversityAtoms` (theorem, [line 299](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L299))

```lean
theorem disjoint_identityAtoms_symmetricDiversityAtoms :
    Disjoint (identityAtoms α) (symmetricDiversityAtoms α)
```

`Cslib.RelationAlgebra.disjoint_identityAtoms_nonsymmetricDiversityAtoms` (theorem, [line 306](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L306))

```lean
theorem disjoint_identityAtoms_nonsymmetricDiversityAtoms :
    Disjoint (identityAtoms α) (nonsymmetricDiversityAtoms α)
```

`Cslib.RelationAlgebra.disjoint_symmetricDiversityAtoms_nonsymmetricDiversityAtoms` (theorem, [line 313](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L313))

```lean
theorem disjoint_symmetricDiversityAtoms_nonsymmetricDiversityAtoms :
    Disjoint (symmetricDiversityAtoms α) (nonsymmetricDiversityAtoms α)
```

`Cslib.RelationAlgebra.setOf_isAtom_eq` (theorem, [line 319](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L319))

```lean
theorem setOf_isAtom_eq : {a : α | IsAtom a} =
    identityAtoms α ∪ symmetricDiversityAtoms α ∪ nonsymmetricDiversityAtoms α
```

`Cslib.RelationAlgebra.identityAtoms_eq_of_isIntegral` (theorem, [line 323](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L323))

```lean
theorem identityAtoms_eq_of_isIntegral [IsIntegral α] : identityAtoms α = {1}
```

`Cslib.RelationAlgebra.even_ncard_nonsymmetricDiversityAtoms` (theorem, [line 331](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L331))

```lean
theorem even_ncard_nonsymmetricDiversityAtoms : Even (nonsymmetricDiversityAtoms α).ncard
```

`Cslib.RelationAlgebra.ncard_setOf_isAtom` (theorem, [line 339](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L339))

```lean
theorem ncard_setOf_isAtom [Finite α] :
    {a : α | IsAtom a}.ncard = (identityAtoms α).ncard +
      (symmetricDiversityAtoms α).ncard + (nonsymmetricDiversityAtoms α).ncard
```

`Cslib.RelationAlgebra.ncard_setOf_isAtom_of_isIntegral` (theorem, [line 344](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L344))

```lean
theorem ncard_setOf_isAtom_of_isIntegral [Finite α] [IsIntegral α] :
    {a : α | IsAtom a}.ncard =
      1 + (symmetricDiversityAtoms α).ncard + (nonsymmetricDiversityAtoms α).ncard
```

`SetRel.mul_eq_comp` (theorem, [line 370](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L370))

```lean
theorem _root_.SetRel.mul_eq_comp : R * S = R.comp S
```

`SetRel.one_eq_id` (theorem, [line 372](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L372))

```lean
theorem _root_.SetRel.one_eq_id : (1 : SetRel α α) = SetRel.id
```

`SetRel.star_eq_inv` (theorem, [line 374](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L374))

```lean
theorem _root_.SetRel.star_eq_inv : star R = R.inv
```

`SetRel.mem_mul` (theorem, [line 376](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L376))

```lean
theorem _root_.SetRel.mem_mul : a ~[R * S] c ↔ ∃ b, a ~[R] b ∧ b ~[S] c
```

`SetRel.mem_one` (theorem, [line 378](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L378))

```lean
theorem _root_.SetRel.mem_one : a ~[(1 : SetRel α α)] b ↔ a = b
```

`SetRel.mem_star` (theorem, [line 380](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L380))

```lean
theorem _root_.SetRel.mem_star : a ~[star R] b ↔ b ~[R] a
```

`SetRel.mem_leftMulResidual` (theorem, [line 382](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L382))

```lean
theorem _root_.SetRel.mem_leftMulResidual : a ~[R ⇨ₗ S] b ↔ ∀ c, b ~[R] c → a ~[S] c
```

`SetRel.mem_rightMulResidual` (theorem, [line 385](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean#L385))

```lean
theorem _root_.SetRel.mem_rightMulResidual : a ~[R ⇨ᵣ S] b ↔ ∀ c, c ~[R] a → c ~[S] b
```

## Depends on

- [Huntington's axioms for Boolean Algebras](../order/huntington.md)
- [Theory of quantales and residuals](../order/residual.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/Basic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Basic.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.Basic.json)
