---
catalog: module
lean: Cslib.Logic.PL.NaturalDeduction.instIsIntuitionisticND₁, Cslib.Logic.PL.NaturalDeduction.derivBotImpCtx, Cslib.Logic.PL.NaturalDeduction.contra, Cslib.Logic.PL.NaturalDeduction.isInconsistent_iff_derivableIn_bot, Cslib.Logic.PL.NaturalDeduction.isConsistent_iff_not_derivableIn_bot, Cslib.Logic.PL.NaturalDeduction.instIsClassicalCPL, Cslib.Logic.PL.NaturalDeduction.byContra, Cslib.Logic.PL.NaturalDeduction.lem, Cslib.Logic.PL.NaturalDeduction.peirce, Cslib.Logic.PL.NaturalDeduction.byCases, Cslib.Logic.PL.NaturalDeduction.impEquivOrNot, Cslib.Logic.PL.NaturalDeduction.imp_equiv_or_not, Cslib.Logic.PL.NaturalDeduction.instIsClassicalLEM, Cslib.Logic.PL.NaturalDeduction.instIsClassicalPeirce, Cslib.Logic.PL.NaturalDeduction.Derivation.collectAx, Cslib.Logic.PL.NaturalDeduction.derivableIn_collect_ax, Cslib.Logic.PL.NaturalDeduction.Derivation.assToAx', Cslib.Logic.PL.NaturalDeduction.Derivation.assToAx, Cslib.Logic.PL.NaturalDeduction.derivableIn_ass_to_ax, Cslib.Logic.PL.NaturalDeduction.Derivation.axToAss, Cslib.Logic.PL.NaturalDeduction.derivableIn_ax_to_ass, Cslib.Logic.PL.NaturalDeduction.derivableIn_union_ax_iff_ctx, Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_exists, Cslib.Logic.PL.NaturalDeduction.derivableIn_nd₁_iff_exists, Cslib.Logic.PL.NaturalDeduction.Derivation.refl, Cslib.Logic.PL.NaturalDeduction.derivableIn_refl, Cslib.Logic.PL.NaturalDeduction.Derivation.trans, Cslib.Logic.PL.NaturalDeduction.derivableIn_trans, Cslib.Logic.PL.NaturalDeduction.Derivation.leftOfAnd, Cslib.Logic.PL.NaturalDeduction.Derivation.rightOfAnd, Cslib.Logic.PL.NaturalDeduction.derivableIn_left_of_singleton_and, Cslib.Logic.PL.NaturalDeduction.derivableIn_right_of_singleton_and, Cslib.Logic.PL.NaturalDeduction.Derivation.mapAnd, Cslib.Logic.PL.NaturalDeduction.map_derivableIn_and, Cslib.Logic.PL.NaturalDeduction.equiv.and, Cslib.Logic.PL.NaturalDeduction.Equiv.and, Cslib.Logic.PL.NaturalDeduction.Derivation.orOfLeft, Cslib.Logic.PL.NaturalDeduction.Derivation.orOfRight, Cslib.Logic.PL.NaturalDeduction.derivableIn_or_of_singleton_left, Cslib.Logic.PL.NaturalDeduction.derivableIn_or_of_singleton_right, Cslib.Logic.PL.NaturalDeduction.Derivation.mapOr, Cslib.Logic.PL.NaturalDeduction.map_derivableIn_or, Cslib.Logic.PL.NaturalDeduction.equiv.or, Cslib.Logic.PL.NaturalDeduction.Equiv.or, Cslib.Logic.PL.NaturalDeduction.Derivation.mapImp, Cslib.Logic.PL.NaturalDeduction.map_derivableIn_imp, Cslib.Logic.PL.NaturalDeduction.equiv.imp, Cslib.Logic.PL.NaturalDeduction.Equiv.imp, Cslib.Logic.PL.NaturalDeduction.Derivation.mapNot, Cslib.Logic.PL.NaturalDeduction.equiv.not, Cslib.Logic.PL.NaturalDeduction.Equiv.not, Cslib.Logic.PL.NaturalDeduction.Derivation.impOfInsertAnd, Cslib.Logic.PL.NaturalDeduction.Derivation.insertAndOfImp, Cslib.Logic.PL.NaturalDeduction.derivableIn_imp_iff_insert_and
statement: formalized
proof: formalized
---

# Auxilliary results on natural deduction

`Cslib.Logics.Propositional.NaturalDeduction.Lemmas`, in [Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean), by Thomas Waring.

> In this file we prove the expected results that `ND₁ T` is always intuitionistic, and that various
> axiomatisations of classical logic (`CPL Atom` using double-negation elimination, `LEM Atom` using
> the law of excluded middle, and `Peirce Atom` using Peirce's law) are classical inference systems.
> We provide derived rules for common intuitionistic and classical proof patterns.

> ### Classes of inference systems

`Cslib.Logic.PL.NaturalDeduction.instIsIntuitionisticND₁` (instance, [line 31](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L31))

```lean
instance instIsIntuitionisticND₁ : IsIntuitionistic (ND₁ T) (Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.derivBotImpCtx` (definition, [line 35](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L35))

> Derivation of efq in an arbitrary context.

```lean
def derivBotImpCtx (Γ : Ctx Atom) (A : Proposition Atom) : (ND T)⇓(Γ ⊢ ⊥ → A)
```

`Cslib.Logic.PL.NaturalDeduction.contra` (definition, [line 39](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L39))

> Prove any proposition from contradictory hypotheses.

```lean
def contra {Γ : Ctx Atom} (A B : Proposition Atom)
    (hΓ : A ∈ Γ := by membership) (hΓ' : (¬A) ∈ Γ := by membership) : (ND T)⇓(Γ ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.isInconsistent_iff_derivableIn_bot` (lemma, [line 43](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L43))

```lean
lemma isInconsistent_iff_derivableIn_bot :
    IsInconsistent (ND₁ T) (Proposition Atom) ↔ DerivableIn (ND₁ T) (⊥ : Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.isConsistent_iff_not_derivableIn_bot` (lemma, [line 47](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L47))

```lean
lemma isConsistent_iff_not_derivableIn_bot :
    IsConsistent (ND₁ T) (Proposition Atom) ↔ ¬ DerivableIn (ND₁ T) (⊥ : Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.instIsClassicalCPL` (instance, [line 52](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L52))

```lean
instance instIsClassicalCPL : IsClassical (ND₁ <| CPL Atom) (Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.byContra` (definition, [line 56](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L56))

> Proof by contradiction as a derived rule.

```lean
def byContra [IsClassical (ND₁ T) (Proposition Atom)] {Γ : Ctx Atom}
    {A : Proposition Atom} (D : (ND T)⇓(insert (¬ A) Γ ⊢ ⊥)) : (ND T)⇓(Γ ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.lem` (definition, [line 61](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L61))

> Law of excluded middle in a classical theory.

```lean
def lem [IsClassical (ND₁ T) (Proposition Atom)] (A : Proposition Atom) : (ND₁ T)⇓(A ∨ ¬ A)
```

`Cslib.Logic.PL.NaturalDeduction.peirce` (definition, [line 68](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L68))

> Peirce's law in a classical theory.

```lean
def peirce [IsClassical (ND₁ T) (Proposition Atom)] (A B : Proposition Atom) :
    (ND₁ T)⇓(((A → B) → A) → A)
```

`Cslib.Logic.PL.NaturalDeduction.byCases` (definition, [line 76](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L76))

> Proof by cases in a classical theory.

```lean
def byCases [IsClassical (ND₁ T) (Proposition Atom)]
    {Γ : Ctx Atom} {A B : Proposition Atom} (D : (ND T)⇓(insert A Γ ⊢ B))
    (D' : (ND T)⇓(insert (¬A) Γ ⊢ B)) : (ND T)⇓(Γ ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.impEquivOrNot` (definition, [line 82](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L82))

> Material implication in a classical theory.

```lean
def impEquivOrNot [IsClassical (ND₁ T) (Proposition Atom)] (A B : Proposition Atom) :
    equiv T (A → B) (B ∨ ¬ A)
```

`Cslib.Logic.PL.NaturalDeduction.imp_equiv_or_not` (theorem, [line 87](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L87))

```lean
theorem imp_equiv_or_not [IsClassical (ND₁ T) (Proposition Atom)] (A B : Proposition Atom) :
    (A → B) ≡[T] B ∨ ¬ A
```

`Cslib.Logic.PL.NaturalDeduction.instIsClassicalLEM` (instance, [line 90](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L90))

```lean
instance instIsClassicalLEM : IsClassical (ND₁ <| LEM Atom) (Proposition Atom)
```

`Cslib.Logic.PL.NaturalDeduction.instIsClassicalPeirce` (instance, [line 97](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L97))

```lean
instance instIsClassicalPeirce : IsClassical (ND₁ <| Peirce Atom) (Proposition Atom)
```

> ### Further operations on deductions

`Cslib.Logic.PL.NaturalDeduction.Derivation.collectAx` (definition, [line 108](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L108))

> Move the axioms used in a derivation `D` to the context, obtaining a derivation in
> intuitionistic logic.

```lean
def Derivation.collectAx {Γ : Ctx Atom} {B : Proposition Atom} :
    (Derivation T Γ B) → Σ Δ : {Δ : Ctx Atom // ↑Δ ⊆ T}, Derivation (IPL Atom) (Γ ∪ Δ) B
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_collect_ax` (theorem, [line 132](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L132))

```lean
theorem derivableIn_collect_ax {Γ : Ctx Atom}
    {B : Proposition Atom} : DerivableIn (ND T) (Γ ⊢ B) →
      ∃ Δ : Ctx Atom, DerivableIn (ND <| IPL Atom) ((Γ ∪ Δ) ⊢ B) ∧ ↑Δ ⊆ T
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.assToAx'` (definition, [line 138](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L138))

> Remove some assumptions by moving them to the axiom set.

```lean
def Derivation.assToAx' {Γ Δ : Ctx Atom} {B : Proposition Atom} :
    Derivation T Γ B → Derivation (T ∪ Δ) (Γ \ Δ) B
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.assToAx` (definition, [line 159](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L159))

> Remove dependence on some assumptions by adding them to the theory.

```lean
def Derivation.assToAx {Γ Δ : Ctx Atom} {B : Proposition Atom}
    (D : Derivation T (Γ ∪ Δ) B) : Derivation (T ∪ Δ) Γ B
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_ass_to_ax` (theorem, [line 162](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L162))

```lean
theorem derivableIn_ass_to_ax {Γ Δ : Ctx Atom}
    {B : Proposition Atom} : DerivableIn (ND T) ((Γ ∪ Δ) ⊢ B) → DerivableIn (ND <| T ∪ Δ) (Γ ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.axToAss` (definition, [line 167](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L167))

> Move a finset of axioms to the context.

```lean
def Derivation.axToAss {Γ Δ : Ctx Atom} {B : Proposition Atom}
    (D : (ND <| T ∪ Δ)⇓(Γ ⊢ B)) : (ND T)⇓((Γ ∪ Δ) ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_ax_to_ass` (theorem, [line 172](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L172))

```lean
theorem derivableIn_ax_to_ass {Γ Δ : Ctx Atom}
    {B : Proposition Atom} : DerivableIn (ND <| T ∪ Δ) (Γ ⊢ B) → DerivableIn (ND T) ((Γ ∪ Δ) ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_union_ax_iff_ctx` (theorem, [line 176](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L176))

```lean
theorem derivableIn_union_ax_iff_ctx {Γ Δ : Ctx Atom} {B : Proposition Atom} :
    DerivableIn (ND <| T ∪ Δ) (Γ ⊢ B) ↔ DerivableIn (ND T) ((Γ ∪ Δ) ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_iff_exists` (theorem, [line 180](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L180))

```lean
theorem derivableIn_iff_exists {Γ : Ctx Atom} {B : Proposition Atom} :
    DerivableIn (ND T) (Γ ⊢ B) ↔
      ∃ Δ : Ctx Atom, DerivableIn (ND <| IPL Atom) ((Γ ∪ Δ) ⊢ B) ∧ ↑Δ ⊆ T
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_nd₁_iff_exists` (theorem, [line 185](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L185))

```lean
theorem derivableIn_nd₁_iff_exists {A : Proposition Atom} :
    DerivableIn (ND₁ T) A ↔ ∃ Γ : Ctx Atom, DerivableIn (ND <| IPL Atom) (Γ ⊢ A) ∧ ↑Γ ⊆ T
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.refl` (definition, [line 193](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L193))

> Derive a proposition from itself.

```lean
def Derivation.refl (A : Proposition Atom) : (ND T)⇓({A} ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_refl` (lemma, [line 195](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L195))

```lean
lemma derivableIn_refl (A : Proposition Atom) : DerivableIn (ND T) ({A} ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.trans` (definition, [line 198](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L198))

> Compose two derivations.

```lean
def Derivation.trans (D : (ND T)⇓({A} ⊢ B)) (D' : (ND T)⇓({B} ⊢ C)) : (ND T)⇓({A} ⊢ C)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_trans` (lemma, [line 201](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L201))

```lean
lemma derivableIn_trans (h : DerivableIn (ND T) ({A} ⊢ B))
    (h' : DerivableIn (ND T) ({B} ⊢ C)) : DerivableIn (ND T) ({A} ⊢ C)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.leftOfAnd` (definition, [line 206](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L206))

> Derive the left conjunct.

```lean
def Derivation.leftOfAnd (A B : Proposition Atom) : (ND T)⇓({A ∧ B} ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.rightOfAnd` (definition, [line 210](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L210))

> Derive the right conjunct.

```lean
def Derivation.rightOfAnd (A B : Proposition Atom) : (ND T)⇓({A ∧ B} ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_left_of_singleton_and` (lemma, [line 213](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L213))

```lean
lemma derivableIn_left_of_singleton_and (A B : Proposition Atom) :
    DerivableIn (ND T) ({A ∧ B} ⊢ A)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_right_of_singleton_and` (lemma, [line 216](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L216))

```lean
lemma derivableIn_right_of_singleton_and (A B : Proposition Atom) :
    DerivableIn (ND T) ({A ∧ B} ⊢ B)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.mapAnd` (definition, [line 220](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L220))

> The conjunction of two derivations.

```lean
def Derivation.mapAnd (DA : (ND T)⇓({A} ⊢ A')) (DB : (ND T)⇓({B} ⊢ B')) :
    (ND T)⇓({A ∧ B} ⊢ A' ∧ B')
```

`Cslib.Logic.PL.NaturalDeduction.map_derivableIn_and` (lemma, [line 224](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L224))

```lean
lemma map_derivableIn_and (hA : DerivableIn (ND T) ({A} ⊢ A'))
    (hB : DerivableIn (ND T) ({B} ⊢ B')) : DerivableIn (ND T) ({A ∧ B} ⊢ A' ∧ B')
```

`Cslib.Logic.PL.NaturalDeduction.equiv.and` (definition, [line 229](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L229))

> The conjunction of two equivalences.

```lean
def equiv.and (eA : equiv T A A') (eB : equiv T B B') : equiv T (A ∧ B) (A' ∧ B')
```

`Cslib.Logic.PL.NaturalDeduction.Equiv.and` (theorem, [line 233](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L233))

```lean
theorem Equiv.and (hA : A ≡[T] A') (hB : B ≡[T] B') : (A ∧ B) ≡[T] (A' ∧ B')
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.orOfLeft` (definition, [line 237](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L237))

> Derive a disjunction from the left disjunct.

```lean
def Derivation.orOfLeft (A B : Proposition Atom) :
  (ND T)⇓({A} ⊢ A ∨ B)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.orOfRight` (definition, [line 241](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L241))

> Derive a disjunction from the right disjunct.

```lean
def Derivation.orOfRight (A B : Proposition Atom) :
  (ND T)⇓({B} ⊢ A ∨ B)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_or_of_singleton_left` (lemma, [line 244](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L244))

```lean
lemma derivableIn_or_of_singleton_left (A B : Proposition Atom) :
    DerivableIn (ND T) ({A} ⊢ A ∨ B)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_or_of_singleton_right` (lemma, [line 247](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L247))

```lean
lemma derivableIn_or_of_singleton_right (A B : Proposition Atom) :
    DerivableIn (ND T) ({B} ⊢ A ∨ B)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.mapOr` (definition, [line 251](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L251))

> The disjunction of two derivations.

```lean
def Derivation.mapOr (DA : (ND T)⇓({A} ⊢ A')) (DB : (ND T)⇓({B} ⊢ B')) :
    (ND T)⇓({A ∨ B} ⊢ A' ∨ B')
```

`Cslib.Logic.PL.NaturalDeduction.map_derivableIn_or` (lemma, [line 254](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L254))

```lean
lemma map_derivableIn_or (hA : DerivableIn (ND T) ({A} ⊢ A'))
    (hB : DerivableIn (ND T) ({B} ⊢ B')) : DerivableIn (ND T) ({A ∨ B} ⊢ A' ∨ B')
```

`Cslib.Logic.PL.NaturalDeduction.equiv.or` (definition, [line 259](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L259))

> The disjunction of two equivalences.

```lean
def equiv.or (eA : equiv T A A') (eB : equiv T B B') : equiv T (A ∨ B) (A' ∨ B')
```

`Cslib.Logic.PL.NaturalDeduction.Equiv.or` (theorem, [line 263](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L263))

```lean
theorem Equiv.or (hA : A ≡[T] A') (hB : B ≡[T] B') : (A ∨ B) ≡[T] (A' ∨ B')
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.mapImp` (definition, [line 267](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L267))

> Lift two derivations to implications.

```lean
def Derivation.mapImp (DA : (ND T)⇓({A'} ⊢ A)) (DB : (ND T)⇓({B} ⊢ B')) :
    (ND T)⇓({A → B} ⊢ A' → B')
```

`Cslib.Logic.PL.NaturalDeduction.map_derivableIn_imp` (lemma, [line 271](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L271))

```lean
lemma map_derivableIn_imp (hA : DerivableIn (ND T) ({A'} ⊢ A))
    (hB : DerivableIn (ND T) ({B} ⊢ B')) : DerivableIn (ND T) ({A → B} ⊢ A' → B')
```

`Cslib.Logic.PL.NaturalDeduction.equiv.imp` (definition, [line 276](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L276))

> Lift two equivalences to implications.

```lean
def equiv.imp (eA : equiv T A A') (eB : equiv T B B') : equiv T (A → B) (A' → B')
```

`Cslib.Logic.PL.NaturalDeduction.Equiv.imp` (theorem, [line 280](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L280))

```lean
theorem Equiv.imp (hA : A ≡[T] A') (hB : B ≡[T] B') : (A → B) ≡[T] (A' → B')
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.mapNot` (definition, [line 284](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L284))

> Modus tollens.

```lean
def Derivation.mapNot (D : (ND T)⇓({A} ⊢ A')) : (ND T)⇓({¬A'} ⊢ ¬A)
```

`Cslib.Logic.PL.NaturalDeduction.equiv.not` (definition, [line 287](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L287))

> Lift an equivalence to negations.

```lean
def equiv.not (e : equiv T A A') : equiv T (¬A) (¬A')
```

`Cslib.Logic.PL.NaturalDeduction.Equiv.not` (theorem, [line 289](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L289))

```lean
theorem Equiv.not (hA : A ≡[T] A') : (¬A) ≡[T] (¬A')
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.impOfInsertAnd` (definition, [line 293](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L293))

> Curry a derivation from a conjunction.

```lean
def Derivation.impOfInsertAnd (D : (ND T)⇓(insert (A ∧ B) Γ ⊢ C)) :
    (ND T)⇓(insert A Γ ⊢ B → C)
```

`Cslib.Logic.PL.NaturalDeduction.Derivation.insertAndOfImp` (definition, [line 301](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L301))

> Uncurry a derivation of an implication.

```lean
def Derivation.insertAndOfImp (D : (ND T)⇓(insert A Γ ⊢ B → C)) : (ND T)⇓(insert (A ∧ B) Γ ⊢ C)
```

`Cslib.Logic.PL.NaturalDeduction.derivableIn_imp_iff_insert_and` (lemma, [line 304](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean#L304))

```lean
lemma derivableIn_imp_iff_insert_and :
    DerivableIn (ND T) (insert A Γ ⊢ B → C) ↔ DerivableIn (ND T) (insert (A ∧ B) Γ ⊢ C)
```

## Depends on

- [API for inference systems](../../../foundations/logic/inferencesystem/basic.md)
- [Natural deduction for propositional logic](basic.md)

## Sources

- [Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/Propositional/NaturalDeduction/Lemmas.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Logics.Propositional.NaturalDeduction.Lemmas.json)
