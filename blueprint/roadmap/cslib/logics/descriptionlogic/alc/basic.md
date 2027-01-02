---
catalog: module
lean: Cslib.Logic.DL.Concept, Cslib.Logic.DL.Interpretation, Cslib.Logic.DL.Interpretation.toModal, Cslib.Logic.DL.Interpretation.toModal_v_iff_conc, Cslib.Logic.DL.Satisfies.alc_atom_iff_conc, Cslib.Logic.DL.Satisfies.alc_exists_iff, Cslib.Logic.DL.Satisfies.alc_forall_iff, Cslib.Logic.DL.Interpretation.interpret, Cslib.Logic.DL.Interpretation.mem_interpret_iff, Cslib.Logic.DL.Interpretation.interpret_top, Cslib.Logic.DL.Interpretation.interpret_bot, Cslib.Logic.DL.TAxiom, Cslib.Logic.DL.Interpretation.SatisfiesTAxiom, Cslib.Logic.DL.TBox, Cslib.Logic.DL.Interpretation.SatisfiesTBox, Cslib.Logic.DL.Entails, Cslib.Logic.DL.Consistent, Cslib.Logic.DL.not_consistent_top_bot, Cslib.Logic.DL.Interpretation.satisfiesTAxiom_of_isEmpty, Cslib.Logic.DL.consistent_of_isEmpty, Cslib.Logic.DL.entails_empty_iff, Cslib.Logic.DL.Assertion, Cslib.Logic.DL.ABox, Cslib.Logic.DL.Interpretation.SatisfiesAssertion, Cslib.Logic.DL.Interpretation.SatisfiesABox
statement: formalized
proof: formalized
---

# The Description Logic ALC

`Cslib.Logics.DescriptionLogic.ALC.Basic`, in [Cslib/Logics/DescriptionLogic/ALC/Basic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean), by Alexandre Rademaker, Guilherme Lima.

> ALC, the *Attributive (Concept) Language with Complements*, is a language for describing classes of
> individuals and the relationships between them. Intuitively, a *concept* is a unary predicate on
> individuals (e.g. `Person`), and a *role* is a binary relation between individuals (e.g.
> `hasChild`). Complex concepts are built from concept names using the Boolean connectives and
> restrictions over roles: `∃R.C` describes the individuals related by `R` to some instance of `C`,
> and `∀R.C` those related by `R` only to instances of `C`.
>
> ALC is a notational variant of the multimodal logic `K_m` [Schild1991]: role names are unary
> modal operators, concept names are atoms, `∀R.C` is `d[R]C` and `∃R.C` is `d⟨R⟩C`. We therefore
> define ALC concepts as modal propositions over the signature `mkUnary Role`, and an interpretation
> as the corresponding Kripke structure. Instance checking is modal satisfaction, written
> `ALC[I,x ⊨ C]`, so that the correspondence of [Schild1991, Theorem 1] holds by construction.
>
> ## Main definitions
>
> - `Concept`: ALC concepts.
> - `Interpretation`: DL interpretations `(Δ, ·ᴵ)` over a domain `Δ`, and
>   `Interpretation.toModal`, the corresponding Kripke structure.
> - `ALC[I,x ⊨ C]`: the individual `x` is an instance of `C` in `I`.
> - `∃ R . C`, `∀ R . C`: notations for the restrictions `d⟨R⟩C` and `d[R]C`.
> - `TAxiom`, `TBox`: concept inclusions `C ⊑ D` and concept equalities `C ≡ D`. A concept equality
>   holds in `I` iff `C` and `D` are logically equivalent (`Proposition.Equiv`) in `I.toModal`.
> - `Entails`: global consequence of a terminological axiom from a TBox.
> - `Consistent`: a TBox is consistent if it has a model.
> - `Assertion`, `ABox`: concept and role assertions about named individuals.
>
> ## References
>
> * [K. Schild, *A Correspondence Theory for Terminological Logics: Preliminary
>   Report*][Schild1991]
> * [F. Baader et al. (eds.), *The Description Logic Handbook*, 2nd ed.][Baader2007]
> * [F. Baader, I. Horrocks, C. Lutz, U. Sattler, *An Introduction to Description Logic*][Baader2017]

`Cslib.Logic.DL.Concept` (abbreviation, [line 57](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L57))

> ALC concepts are multimodal propositions whose operators are role names and whose atoms are
> concept names.

```lean
abbrev Concept (Role ConceptName : Type*)
```

`Cslib.Logic.DL.Interpretation` (structure, [line 66](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L66))

> A DL interpretation. The domain `Δᴵ` is the type `Δ` itself rather than a subset of some
> universe, so `⊤ᴵ = Set.univ` (`Interpretation.interpret_top`). Concept names are interpreted as
> subsets of `Δ` and role names as binary relations on `Δ`.
>
> The DL literature requires domains to be nonempty. As for `FirstOrder.Language.Structure` in
> Mathlib, we do not bundle this requirement: results that depend on it assume `[Nonempty Δ]`
> (e.g. `not_consistent_top_bot`).

```lean
structure Interpretation (Δ Role ConceptName : Type*) where
  /-- Extension of concept names. -/
  conc : ConceptName → Set Δ
  /-- Extension of role names. -/
  role : Role → Δ → Δ → Prop
```

`Cslib.Logic.DL.Interpretation.toModal` (definition, [line 73](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L73))

> The Kripke structure corresponding to an interpretation.

```lean
def Interpretation.toModal (I : Interpretation Δ Role ConceptName) :
    Modal.Model Δ (mkUnary Role) ConceptName
```

`Cslib.Logic.DL.Interpretation.toModal_v_iff_conc` (theorem, [line 94](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L94))

```lean
theorem Interpretation.toModal_v_iff_conc {A : ConceptName} :
    I.toModal.v x A ↔ x ∈ I.conc A
```

`Cslib.Logic.DL.Satisfies.alc_atom_iff_conc` (theorem, [line 98](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L98))

```lean
theorem Satisfies.alc_atom_iff_conc {A : ConceptName} :
    ⇓ALC[I,x ⊨ (.atom A : Concept Role ConceptName)] ↔ x ∈ I.conc A
```

`Cslib.Logic.DL.Satisfies.alc_exists_iff` (theorem, [line 103](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L103))

> Existential restriction `∃R.C`.

```lean
theorem Satisfies.alc_exists_iff {R : Role} :
    ⇓ALC[I,x ⊨ ∃ R . C] ↔ ∃ y, I.role R x y ∧ ⇓ALC[I,y ⊨ C]
```

`Cslib.Logic.DL.Satisfies.alc_forall_iff` (theorem, [line 109](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L109))

> Value restriction `∀R.C`.

```lean
theorem Satisfies.alc_forall_iff {R : Role} :
    ⇓ALC[I,x ⊨ ∀ R . C] ↔ ∀ y, I.role R x y → ⇓ALC[I,y ⊨ C]
```

`Cslib.Logic.DL.Interpretation.interpret` (abbreviation, [line 115](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L115))

> The interpretation `Cᴵ` of a concept under `I`, given by its modal denotation. In the DL
> literature, `Cᴵ` is also called the *extension* of `C` [Baader2017, Chapter 2].

```lean
abbrev Interpretation.interpret (I : Interpretation Δ Role ConceptName)
    (C : Concept Role ConceptName) : Set Δ
```

`Cslib.Logic.DL.Interpretation.mem_interpret_iff` (theorem, [line 120](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L120))

> The set-based reading of instance checking.

```lean
theorem Interpretation.mem_interpret_iff : x ∈ I.interpret C ↔ ⇓ALC[I,x ⊨ C]
```

`Cslib.Logic.DL.Interpretation.interpret_top` (theorem, [line 124](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L124))

```lean
theorem Interpretation.interpret_top : I.interpret (⊤ : Concept Role ConceptName) = Set.univ
```

`Cslib.Logic.DL.Interpretation.interpret_bot` (theorem, [line 129](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L129))

```lean
theorem Interpretation.interpret_bot : I.interpret (⊥ : Concept Role ConceptName) = ∅
```

> ## TBox

`Cslib.Logic.DL.TAxiom` (inductive type, [line 136](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L136))

> Terminological axioms.

```lean
inductive TAxiom (Role ConceptName : Type*) where
  /-- Concept inclusion `C ⊑ D`. -/
  | incl (C D : Concept Role ConceptName)
  /-- Concept equality `C ≡ D`. -/
  | equiv (C D : Concept Role ConceptName)
```

`Cslib.Logic.DL.Interpretation.SatisfiesTAxiom` (definition, [line 144](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L144))

> An interpretation satisfies a terminological axiom.

```lean
def Interpretation.SatisfiesTAxiom (I : Interpretation Δ Role ConceptName) :
    TAxiom Role ConceptName → Prop
```

`Cslib.Logic.DL.TBox` (abbreviation, [line 150](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L150))

> A TBox is a set of terminological axioms.

```lean
abbrev TBox (Role ConceptName : Type*)
```

`Cslib.Logic.DL.Interpretation.SatisfiesTBox` (definition, [line 154](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L154))

> An interpretation satisfies a TBox if it satisfies all of its axioms; such an interpretation
> is called a *model* of the TBox [Baader2007, Chapter 2, p. 56].

```lean
def Interpretation.SatisfiesTBox (I : Interpretation Δ Role ConceptName)
    (T : TBox Role ConceptName) : Prop
```

`Cslib.Logic.DL.Entails` (definition, [line 159](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L159))

> Global consequence: every model of `T` over the domain `Δ` satisfies `ax`.

```lean
def Entails (Δ : Type*) (T : TBox Role ConceptName) (ax : TAxiom Role ConceptName) : Prop
```

`Cslib.Logic.DL.Consistent` (definition, [line 165](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L165))

> A TBox is consistent over the domain `Δ` if it has a model over `Δ`. In the DL literature, a
> TBox is consistent if it has a model over some nonempty domain, so `Δ` is meant to be nonempty:
> over an empty domain every TBox is consistent (`consistent_of_isEmpty`).

```lean
def Consistent (Δ : Type*) (T : TBox Role ConceptName) : Prop
```

`Cslib.Logic.DL.not_consistent_top_bot` (theorem, [line 169](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L169))

> The TBox `{⊤ ⊑ ⊥}` is inconsistent over every nonempty domain.

```lean
theorem not_consistent_top_bot [Nonempty Δ] :
    ¬ Consistent Δ ({.incl ⊤ ⊥} : TBox Role ConceptName)
```

`Cslib.Logic.DL.Interpretation.satisfiesTAxiom_of_isEmpty` (theorem, [line 177](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L177))

> Over an empty domain, every interpretation satisfies every terminological axiom.

```lean
theorem Interpretation.satisfiesTAxiom_of_isEmpty [IsEmpty Δ]
    (I : Interpretation Δ Role ConceptName) (ax : TAxiom Role ConceptName) :
    I.SatisfiesTAxiom ax
```

`Cslib.Logic.DL.consistent_of_isEmpty` (theorem, [line 186](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L186))

> Over an empty domain, every TBox is consistent. This is why results about consistency assume
> `[Nonempty Δ]`.

```lean
theorem consistent_of_isEmpty [IsEmpty Δ] (T : TBox Role ConceptName) : Consistent Δ T
```

`Cslib.Logic.DL.entails_empty_iff` (theorem, [line 190](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L190))

> Subsumption with respect to the empty TBox is validity of `C → D` in `K_m`.

```lean
theorem entails_empty_iff :
    Entails Δ (∅ : TBox Role ConceptName) (.incl C D) ↔
      ∀ I : Interpretation Δ Role ConceptName, ∀ x, ⇓ALC[I,x ⊨ C → D]
```

> ## ABox
>
> In the DL literature, the function `·ᴵ` of an interpretation usually also maps individual names to
> elements of the domain. We keep this map separate, as `ι`, because concepts and TBoxes do not
> mention individual names: `Interpretation` then corresponds exactly to a Kripke structure, and only
> ABoxes depend on `ι`.

`Cslib.Logic.DL.Assertion` (inductive type, [line 204](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L204))

> Assertions about named individuals.

```lean
inductive Assertion (Role ConceptName Individual : Type*) where
  /-- Concept assertion `C(a)`. -/
  | concept (C : Concept Role ConceptName) (a : Individual)
  /-- Role assertion `R(a, b)`. -/
  | role (R : Role) (a b : Individual)
```

`Cslib.Logic.DL.ABox` (abbreviation, [line 211](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L211))

> An ABox is a set of assertions.

```lean
abbrev ABox (Role ConceptName Individual : Type*)
```

`Cslib.Logic.DL.Interpretation.SatisfiesAssertion` (definition, [line 214](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L214))

> An interpretation with an interpretation `ι` of individuals satisfies an assertion.

```lean
def Interpretation.SatisfiesAssertion {Individual : Type*}
    (I : Interpretation Δ Role ConceptName)
    (ι : Individual → Δ) : Assertion Role ConceptName Individual → Prop
```

`Cslib.Logic.DL.Interpretation.SatisfiesABox` (definition, [line 222](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean#L222))

> An interpretation with an interpretation `ι` of individuals satisfies an ABox if it satisfies
> all of its assertions.

```lean
def Interpretation.SatisfiesABox {Individual : Type*}
    (I : Interpretation Δ Role ConceptName)
    (ι : Individual → Δ)
    (A : ABox Role ConceptName Individual) : Prop
```

## Depends on

- [Denotational semantics for Modal Logic](../../modal/denotation.md)

## Proof depends on

- [Unary Modal Logic](../../modal/unary/basic.md)

## Sources

- [Cslib/Logics/DescriptionLogic/ALC/Basic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Logics/DescriptionLogic/ALC/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Logics.DescriptionLogic.ALC.Basic.json)
