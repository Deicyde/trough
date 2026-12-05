---
catalog: module
lean: Cslib.RelationAlgebra.IntegralAtom, Cslib.RelationAlgebra.IntegralAtom.equivOptionSum, Cslib.RelationAlgebra.IntegralAtom.conv, Cslib.RelationAlgebra.IntegralAtom.Cycle, Cslib.RelationAlgebra.IntegralAtom.Cycle.left, Cslib.RelationAlgebra.IntegralAtom.Cycle.right, Cslib.RelationAlgebra.IntegralAtom.Cycle.IsDiversity, Cslib.RelationAlgebra.IntegralAtom.CycleClosure, Cslib.RelationAlgebra.IntegralAtom.conv_one, Cslib.RelationAlgebra.IntegralAtom.conv_symm, Cslib.RelationAlgebra.IntegralAtom.conv_nsymm, Cslib.RelationAlgebra.IntegralAtom.conv_conv, Cslib.RelationAlgebra.IntegralAtom.conv_eq_one_iff, Cslib.RelationAlgebra.IntegralAtom.Cycle.left_left, Cslib.RelationAlgebra.IntegralAtom.Cycle.right_right, Cslib.RelationAlgebra.IntegralAtom.Cycle.right_left_right, Cslib.RelationAlgebra.IntegralAtom.cycleClosure_left, Cslib.RelationAlgebra.IntegralAtom.cycleClosure_right, Cslib.RelationAlgebra.IntegralAtom.Cycle.isDiversity_left, Cslib.RelationAlgebra.IntegralAtom.Cycle.isDiversity_right, Cslib.RelationAlgebra.IntegralAtom.cycleClosure_iff_of_isDiversity, Cslib.RelationAlgebra.IntegralAtom.cycleClosure_one_left, Cslib.RelationAlgebra.IntegralAtom.cycleClosure_one_right, Cslib.RelationAlgebra.IntegralAtom.cycleClosure_one_conv, Cslib.RelationAlgebra.IntegralAtom.ofCycles, Cslib.RelationAlgebra.IntegralAtom.ofCycles_conv, Cslib.RelationAlgebra.IntegralAtom.mem_ofCycles_id, Cslib.RelationAlgebra.IntegralAtom.mem_ofCycles_cycles, Cslib.RelationAlgebra.IntegralAtom.lawfulAtomStructure_ofCycles, Cslib.RelationAlgebra.IntegralAtom.isIntegral_ofCycles, Cslib.RelationAlgebra.IntegralAtom.preimage_singleton_symmetricDiversityAtoms, Cslib.RelationAlgebra.IntegralAtom.preimage_singleton_nonsymmetricDiversityAtoms, Cslib.RelationAlgebra.IntegralAtom.ncard_symmetricDiversityAtoms_ofCycles, Cslib.RelationAlgebra.IntegralAtom.ncard_nonsymmetricDiversityAtoms_ofCycles, Cslib.RelationAlgebra.IntegralAtom.setoid, Cslib.RelationAlgebra.IntegralAtom.IsoClass.ofSymmNsymm, Cslib.RelationAlgebra.IntegralAtom.IsoClass.ofAtoms, Cslib.RelationAlgebra.IntegralAtom.IsoClass.isEmpty_ofAtoms_zero, Cslib.RelationAlgebra.IntegralAtom.IsoClass.card_ofAtoms_succ_eq_sum_ofSymmNsymm
statement: formalized
proof: formalized
---

# Integral atom structures

`Cslib.Foundations.RelationAlgebra.IntegralAtomStructure`, in [Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean), by Chris Henson.

> This module abstractly defines the atoms of an integral relation algebra, along with a
> characterization of its identity and non-identity cycles that form an atom structure when
> shown to be associative.
>
> ## References
>
> * [Steven Givant, *Introduction to Relation Algebras*][Givant2017a], Section 4.2
> * [Steven Givant, *Advanced Topics in Relation Algebras*][Givant2017b], Section 19.3
> * [Peter Jipsen, *Small relation algebras*](https://www1.chapman.edu/~jipsen/gap/ramaddux.html)

`Cslib.RelationAlgebra.IntegralAtom` (inductive type, [line 35](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L35))

> The atoms of an integral atom structure: the identity atom, a type `α` of symmetric diversity atoms,
> and a type `β` of pairs of nonsymmetric atoms.

```lean
inductive IntegralAtom (α β : Type*) where
  /-- The identity atom. -/
  | one
  /-- A symmetric diversity atom. -/
  | symm (a : α)
  /-- A nonsymmetric atom. `nsymm b true` is the converse of `nsymm b false`. -/
  | nsymm (b : β) (conv : Bool)
  deriving DecidableEq
```

`Cslib.RelationAlgebra.IntegralAtom.equivOptionSum` (definition, [line 49](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L49))

> `IntegralAtom α β` as a sum.

```lean
def equivOptionSum : IntegralAtom α β ≃ Option (α ⊕ β × Bool)
```

`Cslib.RelationAlgebra.IntegralAtom.conv` (definition, [line 64](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L64))

> The converse of an atom, where just nonsymmetric atoms are flipped.

```lean
def conv : IntegralAtom α β → IntegralAtom α β
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle` (abbreviation, [line 70](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L70))

> An integral cycle is a triple of integral atoms.

```lean
abbrev Cycle (α β : Type*)
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.left` (definition, [line 73](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L73))

> The left cycle transformation: `t ≤ r * u` implies `u ≤ conv r * t`

```lean
def Cycle.left : Cycle α β → Cycle α β
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.right` (definition, [line 77](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L77))

> The right cycle transformation: `t ≤ r * u` implies `r ≤ t * conv u`

```lean
def Cycle.right : Cycle α β → Cycle α β
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.IsDiversity` (abbreviation, [line 81](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L81))

> A cycle without identity.

```lean
abbrev Cycle.IsDiversity : Cycle α β → Prop
```

`Cslib.RelationAlgebra.IntegralAtom.CycleClosure` (inductive type, [line 85](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L85))

> The union of the Peircean orbits of the diversity generators and all identity cycles.

```lean
inductive CycleClosure (g : Set (Cycle α β)) : Cycle α β → Prop
  | of {c : Cycle α β} : c ∈ g → c.IsDiversity → CycleClosure g c
  | id (x : IntegralAtom α β) : CycleClosure g (x, one, x)
  | left {c : Cycle α β} : CycleClosure g c → CycleClosure g c.left
  | right {c : Cycle α β} : CycleClosure g c → CycleClosure g c.right
```

`Cslib.RelationAlgebra.IntegralAtom.conv_one` (theorem, [line 97](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L97))

```lean
theorem conv_one : conv (one : IntegralAtom α β) = one
```

`Cslib.RelationAlgebra.IntegralAtom.conv_symm` (theorem, [line 100](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L100))

```lean
theorem conv_symm (a : α) : conv (symm a : IntegralAtom α β) = symm a
```

`Cslib.RelationAlgebra.IntegralAtom.conv_nsymm` (theorem, [line 103](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L103))

```lean
theorem conv_nsymm (b : β) (d : Bool) : conv (nsymm b d : IntegralAtom α β) = nsymm b !d
```

`Cslib.RelationAlgebra.IntegralAtom.conv_conv` (theorem, [line 106](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L106))

```lean
theorem conv_conv (x : IntegralAtom α β) : conv (conv x) = x
```

`Cslib.RelationAlgebra.IntegralAtom.conv_eq_one_iff` (theorem, [line 110](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L110))

```lean
theorem conv_eq_one_iff {x : IntegralAtom α β} : conv x = one ↔ x = one
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.left_left` (theorem, [line 114](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L114))

```lean
theorem Cycle.left_left (c : Cycle α β) : c.left.left = c
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.right_right` (theorem, [line 117](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L117))

```lean
theorem Cycle.right_right (c : Cycle α β) : c.right.right = c
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.right_left_right` (theorem, [line 119](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L119))

```lean
theorem Cycle.right_left_right (c : Cycle α β) :
    c.right.left.right = c.left.right.left
```

`Cslib.RelationAlgebra.IntegralAtom.cycleClosure_left` (theorem, [line 123](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L123))

```lean
theorem cycleClosure_left : CycleClosure g c.left ↔ CycleClosure g c
```

`Cslib.RelationAlgebra.IntegralAtom.cycleClosure_right` (theorem, [line 127](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L127))

```lean
theorem cycleClosure_right : CycleClosure g c.right ↔ CycleClosure g c
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.isDiversity_left` (theorem, [line 131](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L131))

```lean
theorem Cycle.isDiversity_left : c.left.IsDiversity ↔ c.IsDiversity
```

`Cslib.RelationAlgebra.IntegralAtom.Cycle.isDiversity_right` (theorem, [line 135](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L135))

```lean
theorem Cycle.isDiversity_right : c.right.IsDiversity ↔ c.IsDiversity
```

`Cslib.RelationAlgebra.IntegralAtom.cycleClosure_iff_of_isDiversity` (theorem, [line 138](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L138))

```lean
theorem cycleClosure_iff_of_isDiversity (hc : c.IsDiversity) :
    CycleClosure g c ↔ c ∈ g ∨ c.left ∈ g ∨ c.right ∈ g ∨ c.right.left ∈ g ∨ c.left.right ∈ g ∨
      c.left.right.left ∈ g
```

`Cslib.RelationAlgebra.IntegralAtom.cycleClosure_one_left` (theorem, [line 150](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L150))

```lean
theorem cycleClosure_one_left : CycleClosure g (one, u, t) ↔ t = u
```

`Cslib.RelationAlgebra.IntegralAtom.cycleClosure_one_right` (theorem, [line 155](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L155))

```lean
theorem cycleClosure_one_right : CycleClosure g (r, one, t) ↔ t = r
```

`Cslib.RelationAlgebra.IntegralAtom.cycleClosure_one_conv` (theorem, [line 159](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L159))

```lean
theorem cycleClosure_one_conv : CycleClosure g (r, u, one) ↔ u = conv r
```

`Cslib.RelationAlgebra.IntegralAtom.ofCycles` (definition, [line 165](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L165))

> Construct an `AtomStructure` from diversity cycle generators. Non-diversity cycles in `g` are
> ignored.

```lean
def ofCycles (g : Set (Cycle α β)) : AtomStructure (IntegralAtom α β)
```

`Cslib.RelationAlgebra.IntegralAtom.ofCycles_conv` (theorem, [line 171](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L171))

```lean
theorem ofCycles_conv (g : Set (Cycle α β)) (x : IntegralAtom α β) :
    (ofCycles g).conv x = conv x
```

`Cslib.RelationAlgebra.IntegralAtom.mem_ofCycles_id` (theorem, [line 175](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L175))

```lean
theorem mem_ofCycles_id {x : IntegralAtom α β} : x ∈ (ofCycles g).id ↔ x = one
```

`Cslib.RelationAlgebra.IntegralAtom.mem_ofCycles_cycles` (theorem, [line 181](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L181))

```lean
theorem mem_ofCycles_cycles : c ∈ (ofCycles g).cycles ↔ CycleClosure g c
```

`Cslib.RelationAlgebra.IntegralAtom.lawfulAtomStructure_ofCycles` (theorem, [line 183](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L183))

```lean
theorem lawfulAtomStructure_ofCycles (g : Set (Cycle α β))
    (hassoc : ∀ {r q p u t}, Cycle.IsDiversity (r, u, t) →
      CycleClosure g (r, q, p) → CycleClosure g (u, t, q) →
      ∃ q', CycleClosure g (q', t, p) ∧ CycleClosure g (r, u, q')) :
    LawfulAtomStructure (ofCycles g)
```

`Cslib.RelationAlgebra.IntegralAtom.isIntegral_ofCycles` (theorem, [line 198](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L198))

> The complex algebra constructed from diversity cycles is integral.

```lean
theorem isIntegral_ofCycles (g : Set (Cycle α β)) [LawfulAtomStructure (ofCycles g)] :
    IsIntegral (ComplexAlgebra (ofCycles g))
```

`Cslib.RelationAlgebra.IntegralAtom.preimage_singleton_symmetricDiversityAtoms` (theorem, [line 202](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L202))

```lean
theorem preimage_singleton_symmetricDiversityAtoms (g : Set (Cycle α β))
    [LawfulAtomStructure (ofCycles g)] :
    singleton ⁻¹' symmetricDiversityAtoms (ComplexAlgebra (ofCycles g)) = Set.range symm
```

`Cslib.RelationAlgebra.IntegralAtom.preimage_singleton_nonsymmetricDiversityAtoms` (theorem, [line 208](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L208))

```lean
theorem preimage_singleton_nonsymmetricDiversityAtoms (g : Set (Cycle α β))
    [LawfulAtomStructure (ofCycles g)] :
    singleton ⁻¹' nonsymmetricDiversityAtoms (ComplexAlgebra (ofCycles g)) =
      Set.range (Function.uncurry nsymm)
```

`Cslib.RelationAlgebra.IntegralAtom.ncard_symmetricDiversityAtoms_ofCycles` (theorem, [line 215](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L215))

```lean
theorem ncard_symmetricDiversityAtoms_ofCycles (g : Set (Cycle α β))
    [LawfulAtomStructure (ofCycles g)] :
    (symmetricDiversityAtoms (ComplexAlgebra (ofCycles g))).ncard = Nat.card α
```

`Cslib.RelationAlgebra.IntegralAtom.ncard_nonsymmetricDiversityAtoms_ofCycles` (theorem, [line 222](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L222))

```lean
theorem ncard_nonsymmetricDiversityAtoms_ofCycles (g : Set (Cycle α β))
    [LawfulAtomStructure (ofCycles g)] :
    (nonsymmetricDiversityAtoms (ComplexAlgebra (ofCycles g))).ncard = 2 * Nat.card β
```

`Cslib.RelationAlgebra.IntegralAtom.setoid` (instance, [line 233](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L233))

```lean
instance setoid (α β : Type*) :
    Setoid {g : Set (Cycle α β) // LawfulAtomStructure (ofCycles g)}
```

`Cslib.RelationAlgebra.IntegralAtom.IsoClass.ofSymmNsymm` (abbreviation, [line 250](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L250))

> The set of isomorphism classes with `s` symmetric diversity atoms and `n` pairs of nonsymmetric
> atoms. This is an abbrev for the convenience of matching the usual convention without making proofs
> more complicated.

```lean
abbrev ofSymmNsymm (s n : ℕ) : Type
```

`Cslib.RelationAlgebra.IntegralAtom.IsoClass.ofAtoms` (abbreviation, [line 253](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L253))

> The set of isomorphism classes with `k` atoms.

```lean
abbrev ofAtoms (k : ℕ) : Type
```

`Cslib.RelationAlgebra.IntegralAtom.IsoClass.isEmpty_ofAtoms_zero` (theorem, [line 255](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L255))

```lean
theorem isEmpty_ofAtoms_zero : IsEmpty (ofAtoms 0)
```

`Cslib.RelationAlgebra.IntegralAtom.IsoClass.card_ofAtoms_succ_eq_sum_ofSymmNsymm` (theorem, [line 258](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean#L258))

```lean
theorem card_ofAtoms_succ_eq_sum_ofSymmNsymm (k : ℕ) :
    Nat.card (ofAtoms (k + 1)) =
      ∑ n ∈ Finset.range (k / 2 + 1), Nat.card (ofSymmNsymm (k - 2 * n) n)
```

> ### Counts of isomorphism classes
>
> The following statements are all of the known counts of isomorphism classes of finite integral
> relation algebras, by symmetric and nonsymmetric atoms as well as overall.
>
> They will certainly be too computationally expensive to prove here, but we
> provide their statements as a reference. Proofs of the `ofAtoms` statements can start with
> `simp [card_ofAtoms_succ_eq_sum_ofSymmNsymm, Finset.sum_range_succ]` and then use each of
> the `ofSymmNsymm` results.

## Depends on

- [Atom structures](atomstructure.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralAtomStructure.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.IntegralAtomStructure.json)
