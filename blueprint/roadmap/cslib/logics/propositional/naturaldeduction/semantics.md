---
catalog: module
lean: Cslib.Logic.PL.NaturalDeduction.Valuation, Cslib.Logic.PL.NaturalDeduction.Valuation.interp, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_atom, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_bot, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_top, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_and, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_or, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_imp, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_not, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_finiteAnd, Cslib.Logic.PL.NaturalDeduction.Valuation.interp_finiteOr, Cslib.Logic.PL.NaturalDeduction.Valuation.Valid, Cslib.Logic.PL.NaturalDeduction.Valuation.valid_iff, Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn, Cslib.Logic.PL.NaturalDeduction.interp_eq_top_of_derivableIn, Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn_ipl, Cslib.Logic.PL.NaturalDeduction.isConsistent_nd₁_ipl, Cslib.Logic.PL.NaturalDeduction.isConsistent_nd_ipl, Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn_cpl, Cslib.Logic.PL.NaturalDeduction.isConsistent_nd₁_cpl, Cslib.Logic.PL.NaturalDeduction.isConsistent_nd_cpl, Cslib.Logic.PL.NaturalDeduction.Lindenbaum, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.partialOrder, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.lattice, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.boundedOrder, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.heytingAlgebra, Cslib.Logic.PL.NaturalDeduction.Lidenbaum.booleanAlgebra, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.val, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.val_spec, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.val_interp_of_mem, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.derivableIn_of_interp_eq_top, Cslib.Logic.PL.NaturalDeduction.Lindenbaum.derivableIn_of_valid, Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_forall_interp_eq_top, Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_forall_valid, Cslib.Logic.PL.NaturalDeduction.derivableIn_ipl_iff_forall_valid, Cslib.Logic.PL.NaturalDeduction.derivableIn_cpl_iff_forall_valid
statement: formalized
proof: formalized
---

# Heyting-algebra semantics for propositional logic

`Cslib.Logics.Propositional.NaturalDeduction.Semantics`, in [Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean), by Thomas Waring.

> This file proves soundness and completeness of Heyting-algebra semantics for propositional logic.
>
> ## Main Results
>
> * `Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn` : derivable sequents are valid (soundness).
> * `Cslib.Logic.PL.NaturalDeduction.Lindenbaum.derivableIn_of_valid` : sequents valid in the
>   Lindenbaum algebra are derivable (completeness).
> * `Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_forall_valid` : a sequent is derivable if and
>   only iff it is valid for all valuations.
>
> ## References
>
> * [Sorensen & Urzyczyn, *Lectures on the Curry-Howard Isomorphism*][SorensenUrzyczyn2006]

`Cslib.Logic.PL.NaturalDeduction.Valuation` (abbreviation, [line 39](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L39))

> A valution of propositional atoms into a type, intended to be a Heyting algebra.

```lean
abbrev Valuation (Atom H : Type*)
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp` (definition, [line 49](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L49))

> Extend the valuation `v : Atom → H` to all propositions using the Heyting algebra operations on
> `H`.

```lean
def interp (v : Valuation Atom H) : Proposition Atom → H
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_atom` (lemma, [line 56](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L56))

```lean
lemma interp_atom {x} : v.interp (atom x) = v x
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_bot` (lemma, [line 57](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L57))

```lean
lemma interp_bot : v.interp ⊥ = ⊥
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_top` (lemma, [line 58](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L58))

```lean
lemma interp_top : v.interp ⊤ = ⊤
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_and` (lemma, [line 59](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L59))

```lean
lemma interp_and {A B} : v.interp (A ∧ B) = v.interp A ⊓ v.interp B
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_or` (lemma, [line 60](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L60))

```lean
lemma interp_or {A B} : v.interp (A ∨ B) = v.interp A ⊔ v.interp B
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_imp` (lemma, [line 61](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L61))

```lean
lemma interp_imp {A B} : v.interp (A → B) = v.interp A ⇨ v.interp B
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_not` (lemma, [line 62](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L62))

```lean
lemma interp_not {A} : v.interp (¬A) = (v.interp A)ᶜ
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_finiteAnd` (lemma, [line 64](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L64))

```lean
lemma interp_finiteAnd [DecidableEq Atom] {Γ : List (Proposition Atom)} :
    v.interp ⋀Γ = Γ.toFinset.inf v.interp
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.interp_finiteOr` (lemma, [line 68](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L68))

```lean
lemma interp_finiteOr [DecidableEq Atom] {Γ : List (Proposition Atom)} :
    v.interp ⋁Γ = Γ.toFinset.sup v.interp
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.Valid` (definition, [line 74](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L74))

> A sequent is valid if the `inf` of the interpretations of its premises are not larger than the
> interpretation of its conclusion.

```lean
def Valid (v : Valuation Atom H) : Sequent (Atom := Atom) → Prop
```

`Cslib.Logic.PL.NaturalDeduction.Valuation.valid_iff` (lemma, [line 77](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L77))

```lean
lemma valid_iff {Γ : Ctx Atom} {A : Proposition Atom} :
    v.Valid (Γ ⊢ A) ↔ Γ.inf v.interp ≤ v.interp A
```

`Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn` (theorem, [line 84](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L84))

> The **soundness theorem** for natural deduction: for any derivable sequent `A₁, ..., Aₙ ⊢ B`,
> and any valuation `v` into a Heyting algebra `H`, `v.interp A₁ ⊓ ... ⊓ v.interp Aₙ ≤ v.interp B`.

```lean
theorem valid_of_derivableIn (hv : ∀ B ∈ T, v.interp B = ⊤)
    {Γ : Ctx Atom} {A : Proposition Atom} (h : DerivableIn (ND T) (Γ ⊢ A)) :
    v.Valid (Γ ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.interp_eq_top_of_derivableIn` (theorem, [line 103](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L103))

```lean
theorem interp_eq_top_of_derivableIn (hv : ∀ B ∈ T, v.interp B = ⊤)
    {A : Proposition Atom} (h : DerivableIn (ND₁ T) A) : v.interp A = ⊤
```

`Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn_ipl` (theorem, [line 107](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L107))

```lean
theorem valid_of_derivableIn_ipl {Γ : Ctx Atom}
    {A : Proposition Atom} (h : DerivableIn (ND <| IPL Atom) (Γ ⊢ A)) :
    v.Valid (Γ ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.isConsistent_nd₁_ipl` (theorem, [line 111](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L111))

```lean
theorem isConsistent_nd₁_ipl : IsConsistent (ND₁ <| IPL Atom) (Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.isConsistent_nd_ipl` (theorem, [line 116](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L116))

```lean
theorem isConsistent_nd_ipl : IsConsistent (ND <| IPL Atom) (Sequent (Atom := Atom))
```

`Cslib.Logic.PL.NaturalDeduction.valid_of_derivableIn_cpl` (theorem, [line 121](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L121))

```lean
theorem valid_of_derivableIn_cpl {H : Type*} [BooleanAlgebra H]
    {v : Valuation Atom H} {Γ : Ctx Atom} {A : Proposition Atom}
    (h : DerivableIn (ND <| CPL Atom) (Γ ⊢ A)) : v.Valid (Γ ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.isConsistent_nd₁_cpl` (theorem, [line 126](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L126))

```lean
theorem isConsistent_nd₁_cpl : IsConsistent (ND₁ <| CPL Atom) (Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.isConsistent_nd_cpl` (theorem, [line 131](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L131))

```lean
theorem isConsistent_nd_cpl : IsConsistent (ND <| CPL Atom) (Sequent (Atom := Atom))
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum` (definition, [line 137](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L137))

> The Lindenbaum algebra of propositions modulo `T`-equivalence.

```lean
def Lindenbaum (T : Set (Proposition Atom))
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.partialOrder` (instance, [line 139](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L139))

```lean
instance Lindenbaum.partialOrder : PartialOrder (Lindenbaum T)
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.lattice` (instance, [line 149](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L149))

```lean
instance Lindenbaum.lattice : Lattice (Lindenbaum T)
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.boundedOrder` (instance, [line 160](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L160))

```lean
instance Lindenbaum.boundedOrder : BoundedOrder (Lindenbaum T)
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.heytingAlgebra` (instance, [line 166](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L166))

```lean
instance Lindenbaum.heytingAlgebra : HeytingAlgebra (Lindenbaum T)
```

`Cslib.Logic.PL.NaturalDeduction.Lidenbaum.booleanAlgebra` (instance, [line 173](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L173))

```lean
instance Lidenbaum.booleanAlgebra [IsClassical (ND₁ T) (Proposition Atom)] :
    BooleanAlgebra (Lindenbaum T)
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.val` (definition, [line 182](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L182))

> The canonical valuation into the Lindenbaum algebra of a set of axioms.

```lean
def Lindenbaum.val (T : Set (Proposition Atom)) : Valuation Atom (Lindenbaum T)
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.val_spec` (theorem, [line 184](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L184))

```lean
theorem Lindenbaum.val_spec (A : Proposition Atom) : (Lindenbaum.val T).interp A = ⟦A⟧
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.val_interp_of_mem` (theorem, [line 192](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L192))

```lean
theorem Lindenbaum.val_interp_of_mem (A : Proposition Atom) (hA : A ∈ T) :
    (Lindenbaum.val T).interp A = ⊤
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.derivableIn_of_interp_eq_top` (theorem, [line 199](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L199))

> The **completeness theorem** for the Lindenbaum algebra of `T`: any proposition whose
> interpretation for the canonical valuation is the top element is derivable.

```lean
theorem Lindenbaum.derivableIn_of_interp_eq_top {A : Proposition Atom} (h : (val T).interp A = ⊤) :
    DerivableIn (ND₁ T) A
```

`Cslib.Logic.PL.NaturalDeduction.Lindenbaum.derivableIn_of_valid` (theorem, [line 206](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L206))

> The **strong completeness theorem** for the Lindenbaum algebra of `T`: if a sequent is valid
> for the canonical valuation, it is derivable.

```lean
theorem Lindenbaum.derivableIn_of_valid {Γ : Ctx Atom} {A : Proposition Atom}
    (h : (val T).Valid (Γ ⊢ A)) : DerivableIn (ND T) (Γ ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_forall_interp_eq_top` (theorem, [line 214](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L214))

> Natural deduction is sound and complete for valuations into Heyting algebras.

```lean
theorem derivableIn_iff_forall_interp_eq_top {A : Proposition Atom} :
    DerivableIn (ND₁ T) A ↔ ∀ {H : Type u} [HeytingAlgebra H] {v : Valuation Atom H},
      (∀ B ∈ T, v.interp B = ⊤) → v.interp A = ⊤
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_forall_valid` (theorem, [line 221](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L221))

> Natural deduction is strongly sound and complete for valuations into Heyting algebras.

```lean
theorem derivableIn_iff_forall_valid {Γ : Ctx Atom} {A : Proposition Atom} :
    DerivableIn (ND T) (Γ ⊢ A) ↔ ∀ {H : Type u} [HeytingAlgebra H] {v : Valuation Atom H},
      (∀ B ∈ T, v.interp B = ⊤) → Γ.inf v.interp ≤ v.interp A
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_ipl_iff_forall_valid` (theorem, [line 227](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L227))

```lean
theorem derivableIn_ipl_iff_forall_valid {Γ : Ctx Atom} {A : Proposition Atom} :
    DerivableIn (ND <| IPL Atom) (Γ ⊢ A) ↔
      ∀ {H : Type u} [HeytingAlgebra H] (v : Valuation Atom H), v.Valid (Γ ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_cpl_iff_forall_valid` (theorem, [line 233](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean#L233))

```lean
theorem derivableIn_cpl_iff_forall_valid {Γ : Ctx Atom} {A : Proposition Atom} :
    DerivableIn (ND <| CPL Atom) (Γ ⊢ A) ↔
      ∀ {H : Type u} [BooleanAlgebra H] (v : Valuation Atom H), v.Valid (Γ ⊢ A)
```

## Depends on

- [API for inference systems](../../../foundations/logic/inferencesystem/basic.md)
- [Natural deduction for propositional logic](basic.md)

## Proof depends on

- [Auxilliary results on natural deduction](lemmas.md)

## Sources

- [Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Semantics.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Logics.Propositional.NaturalDeduction.Semantics.json)
