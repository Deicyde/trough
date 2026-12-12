---
declaration: section
origin: cited
lean: AlgebraicGeometry.Space.isRightDerivedFunctor_quasicoherentPushforwardMapDerivedCategory, AlgebraicGeometry.Space.derivedQuasicoherentComparisonSquareOfIsAffineHom, AlgebraicGeometry.Space.derivedModulePushforwardCompDerivedCoheratorIso, AlgebraicGeometry.Space.inclusionAdjunctionGlobalSectionsAssociated_of_isAffineSpace, AlgebraicGeometry.Space.coheratorIsoGlobalSectionsAssociated_of_isAffineSpace, AlgebraicGeometry.Space.derivedCoheratorIsoComparisonInv_of_isAffineSpace, AlgebraicGeometry.Space.derivedCoheratorIsoDerivedGlobalSectionsAssociated_of_isAffineSpace, AlgebraicGeometry.Space.quasicoherentDerivedComparison_isEquivalence_of_affineEtaleDerivedPushforwardSquareCommutes
statement: formalized
proof: formalized
---

# 75.11 The coherator

Section 75.11 of the Stacks Project, [Tag 08GX](https://stacks.math.columbia.edu/tag/08GX). 6 tags here are carried by 12 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 08GY, a lemma

[Tag 08GY](https://stacks.math.columbia.edu/tag/08GY) in the Stacks Project.

**`AlgebraicGeometry.Space.isRightDerivedFunctor_quasicoherentPushforwardMapDerivedCategory`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/AffineDerivedQuasicoherentPushforward.lean, line 137](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/AffineDerivedQuasicoherentPushforward.lean#L137). The attribute's comment: “the derived functor”.

> **[Stacks, Tag 08GY], the derived functor.**  Let `f : X ⟶ Y` be an affine morphism of
> algebraic spaces over a scheme `S`.  Then direct image defines a derived functor
> `f_* : D(QCoh(𝒪_X)) ⥤ D(QCoh(𝒪_Y))`: the functor induced on the unbounded derived categories by
> the exact functor `AlgebraicGeometry.Space.quasicoherentPushforward` is a total right derived
> functor of it.  No resolutions are involved, and the derived functor is computed by applying
> `f_*` to a representative complex, which is how the source states it.
>
> The structure map is `CategoryTheory.Functor.mapDerivedCategoryFactorsh.inv`, which exhibits the
> induced functor as a lift through the localization `DerivedCategory.Qh`; a lift of a functor that
> inverts the quasi-isomorphisms is a right derived functor for the inverse of the lifting
> isomorphism.

```lean
theorem isRightDerivedFunctor_quasicoherentPushforwardMapDerivedCategory (f : X ⟶ Y)
    (hf : IsAffineHom B S hS f.hom) :
    letI := preservesFiniteColimitsQuasicoherentPushforwardOfIsAffineHom B S hS f hf
    Functor.IsRightDerivedFunctor
      (quasicoherentPushforward B S hS f
        (pushforwardPreservesQuasicoherence_of_isAffineHom B S hS f hf)).mapDerivedCategory
      (quasicoherentPushforward B S hS f
          (pushforwardPreservesQuasicoherence_of_isAffineHom B S hS f
            hf)).mapDerivedCategoryFactorsh.inv
      (HomotopyCategory.quasiIso (QuasicoherentSheaves.{u, u} B S hS X.obj X.property)
        (ComplexShape.up ℤ))
```

**`AlgebraicGeometry.Space.derivedQuasicoherentComparisonSquareOfIsAffineHom`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/AffineDerivedQuasicoherentPushforward.lean, line 202](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/AffineDerivedQuasicoherentPushforward.lean#L202). The attribute's comment: “the commuting square”.

> **[Stacks, Tag 08GY], the commuting square.**  Let `f : X ⟶ Y` be an affine morphism of
> algebraic spaces over a scheme `S`, and let `Rf_*` be a total right derived functor of the direct
> image of all `𝒪_X`-modules, with derivation unit `α`.  Then the square
>
> `D(QCoh(𝒪_X)) ⟶ D_QCoh(𝒪_X) ⟶^{Rf_*} D_QCoh(𝒪_Y)`,
> `D(QCoh(𝒪_X)) ⟶^{f_*} D(QCoh(𝒪_Y)) ⟶ D_QCoh(𝒪_Y)`
>
> commutes, its rows being the comparison functor of [Stacks, Tag 08F1] and its left edge the
> derived functor of
> `AlgebraicGeometry.Space.isRightDerivedFunctor_quasicoherentPushforwardMapDerivedCategory`.
>
> This is `AlgebraicGeometry.Space.derivedQuasicoherentComparisonSquare` with both of its inputs
> supplied: right exactness of the quasi-coherent direct image by
> `AlgebraicGeometry.Space.preservesFiniteColimitsQuasicoherentPushforwardOfIsAffineHom`, and that
> a complex of quasi-coherent modules computes its derived direct image by
> `AlgebraicGeometry.Space.isIso_derivedModulePushforwardUnit_app_of_isQuasicoherentOnSite`.

```lean
noncomputable def derivedQuasicoherentComparisonSquareOfIsAffineHom :
    letI := preservesFiniteColimitsQuasicoherentPushforwardOfIsAffineHom B S hS f hf
    (quasicoherentPushforward B S hS f
          (pushforwardPreservesQuasicoherence_of_isAffineHom B S hS f hf)).mapDerivedCategory ⋙
        quasicoherentDerivedComparisonSchemeUniverse B S hS Y.obj Y.property ⋙
          (DerivedCategoryB.derivedCategoryB
            (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
              (Stacks.SheafOfModules.Tensor.ringSheaf
                  (smallEtaleRingedSite B S hS Y.obj Y.property).O))).ι ≅
      quasicoherentDerivedComparisonSchemeUniverse B S hS X.obj X.property ⋙
        (DerivedCategoryB.derivedCategoryB
          (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
            (Stacks.SheafOfModules.Tensor.ringSheaf
                (smallEtaleRingedSite B S hS X.obj X.property).O))).ι ⋙
        Rf
```

## Tag 08GZ, a lemma

[Tag 08GZ](https://stacks.math.columbia.edu/tag/08GZ) in the Stacks Project.

**`AlgebraicGeometry.Space.derivedModulePushforwardCompDerivedCoheratorIso`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/CoheratorFlatPushforwardQcqs.lean, line 359](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/CoheratorFlatPushforwardQcqs.lean#L359). The attribute's comment: “RQ\_Y ∘ Rf\_* = Φ ∘ RQ\_X, the source's equality as a natural isomorphism, for a flat, quasi-compact, quasi-separated morphism of algebraic spaces; Stacks 03M9, 03GA and 077V (1) are proved in the library”.

> **The derived coherator commutes with the direct image along a flat morphism.**  Let
> `f : X ⟶ Y` be a quasi-compact, quasi-separated and flat morphism of algebraic spaces over `S`,
> and let `Φ : D(QCoh(𝒪_X)) ⥤ D(QCoh(𝒪_Y))` be the right derived functor of
> `f_* : QCoh(𝒪_X) ⥤ QCoh(𝒪_Y)`.  Then `RQ_Y ∘ Rf_* = Φ ∘ RQ_X`, as a natural isomorphism
> `Rf_* ⋙ RQ_Y ≅ RQ_X ⋙ Φ`.
>
> Here `Rf_*` is `AlgebraicGeometry.Space.derivedModulePushforward`, `RQ_X` and `RQ_Y` are
> `AlgebraicGeometry.Space.derivedCoherator`, and `Φ` is
> `AlgebraicGeometry.Space.derivedQuasicoherentPushforward` at the preservation of quasi-coherence of
> Stacks 03M9.

```lean
def derivedModulePushforwardCompDerivedCoheratorIso (f : X ⟶ Y)
    (hfqc : IsQuasiCompact B S hS f.hom) (hfqs : IsQuasiSeparated B S hS f.hom)
    (hflat : IsFlat B S hS f.hom) :
    derivedModulePushforward B S hS f ⋙ derivedCoherator B S hS Y.obj Y.property ≅
      derivedCoherator B S hS X.obj X.property ⋙ derivedQuasicoherentPushforward B S hS f
        (pushforwardPreservesQuasicoherence_of_qcqs B S hS f hfqc hfqs)
```

## Tag 08H0, a lemma

[Tag 08H0](https://stacks.math.columbia.edu/tag/08H0) in the Stacks Project.

**`AlgebraicGeometry.Space.inclusionAdjunctionGlobalSectionsAssociated_of_isAffineSpace`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceCoheratorAssociatedModule.lean, line 205](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceCoheratorAssociatedModule.lean#L205). The attribute's comment: “part (1): for affine X, F ↦ Γ(X, F)^~ is right adjoint to QCoh(O\_X) ⊆ Mod(O\_X)”.

> **Stacks 08H0 (1).**  Let `X` be an affine algebraic space over a scheme `S` and set
> `A = Γ(X, 𝒪_X)`.  The functor sending an `𝒪_X`-module `𝓕` to the quasi-coherent `𝒪_X`-module
> associated to the `A`-module `Γ(X, 𝓕)` is a right adjoint of the inclusion
> `QCoh(𝒪_X) ⥤ Mod(𝒪_X)`; that is, it is a coherator of `X` in the sense of Stacks 077V (2).
>
> The proof is the source's: composing the adjunction `(-)^~ ⋙ ι ⊣ Γ(X, -)` of the affine case of
> Stacks 01BH (4) with the adjunction `((-)^~)^{-1} ⊣ (-)^~` of the associated-module equivalence
> gives `((-)^~)^{-1} ⋙ (-)^~ ⋙ ι ⊣ Γ(X, -) ⋙ (-)^~`, and the left-hand side is `ι` by the counit
> of the equivalence.

```lean
def inclusionAdjunctionGlobalSectionsAssociated_of_isAffineSpace :
    (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
      ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS F hF).O))).ι ⊣
      affineSpaceGlobalSections B S hS F hF hAffine ⋙
        (affineSpaceAssociatedModuleEquivalence B S hS F hF hAffine).functor
```

**`AlgebraicGeometry.Space.coheratorIsoGlobalSectionsAssociated_of_isAffineSpace`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceCoheratorAssociatedModule.lean, line 235](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceCoheratorAssociatedModule.lean#L235). The attribute's comment: “part (1): for affine X, the coherator Q\_X is naturally isomorphic to F ↦ Γ(X, F)^~”.

> **Stacks 08H0 (1).**  Let `X` be an affine algebraic space over a scheme `S` and set
> `A = Γ(X, 𝒪_X)`.  The coherator `Q_X : Mod(𝒪_X) ⥤ QCoh(𝒪_X)` of Stacks 077V (2) is naturally
> isomorphic to the functor sending `𝓕` to the quasi-coherent `𝒪_X`-module associated to the
> `A`-module `Γ(X, 𝓕)`.
>
> Both are right adjoints of the inclusion `QCoh(𝒪_X) ⥤ Mod(𝒪_X)` — the coherator by
> `AlgebraicGeometry.Space.coheratorAdjunction` and the other by
> `AlgebraicGeometry.Space.inclusionAdjunctionGlobalSectionsAssociated_of_isAffineSpace` — and a
> right adjoint is unique up to a unique natural isomorphism.

```lean
def coheratorIsoGlobalSectionsAssociated_of_isAffineSpace :
    coherator B S hS F hF ≅
      affineSpaceGlobalSections B S hS F hF hAffine ⋙
        (affineSpaceAssociatedModuleEquivalence B S hS F hF hAffine).functor
```

**`AlgebraicGeometry.Space.derivedCoheratorIsoComparisonInv_of_isAffineSpace`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceCoheratorComparisonInverse.lean, line 53](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceCoheratorComparisonInverse.lean#L53). The attribute's comment: “part (3): for affine X, RQ\_X restricted to D\_QCoh(O\_X) is naturally isomorphic to the inverse of the comparison equivalence D(QCoh(O\_X)) → D\_QCoh(O\_X) of 08F1”.

> **Stacks 08H0 (3).**  On an affine algebraic space the derived coherator `RQ_X`, restricted
> to the complexes of `𝒪_X`-modules with quasi-coherent cohomology, is naturally isomorphic to the
> inverse of the comparison functor `i_X : D(QCoh(𝒪_X)) ⥤ D_QCoh(𝒪_X)` of Stacks 08F1.

```lean
def derivedCoheratorIsoComparisonInv_of_isAffineSpace (hAffine : IsAffineSpace B S hS F) :
    letI := isEquivalence_quasicoherentDerivedComparison_of_isAffineSpace B S hS F hF hAffine
    (DerivedCategoryB.derivedCategoryB
        (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
          ((Stacks.SheafOfModules.Tensor.ringSheaf
            (smallEtaleRingedSite B S hS F hF).O)))).ι ⋙ derivedCoherator B S hS F hF ≅
      (quasicoherentDerivedComparison B S hS F hF).inv
```

**`AlgebraicGeometry.Space.derivedCoheratorIsoDerivedGlobalSectionsAssociated_of_isAffineSpace`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceDerivedCoheratorAssociatedModule.lean, line 109](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/AffineSpaceDerivedCoheratorAssociatedModule.lean#L109). The attribute's comment: “part (2): for affine X, RQ\_X is naturally isomorphic to E ↦ RΓ(X, E)^~ on the unbounded derived category”.

> **Stacks 08H0 (2).**  Let `X` be an affine algebraic space over a scheme `S` and set
> `A = Γ(X, 𝒪_X)`.  The derived coherator `RQ_X : D(𝒪_X) ⥤ D(QCoh(𝒪_X))` sends an object `E` of
> `D(𝒪_X)` to the complex of quasi-coherent `𝒪_X`-modules associated to the object `RΓ(X, E)` of
> `D(A)`.

```lean
def derivedCoheratorIsoDerivedGlobalSectionsAssociated_of_isAffineSpace :
    derivedCoherator B S hS F hF ≅
      affineSpaceDerivedGlobalSections B S hS F hF hAffine ⋙
        (affineSpaceAssociatedModuleEquivalence B S hS F hF hAffine).functor.mapDerivedCategory
```

## Tag 09TG, a lemma

[Tag 09TG](https://stacks.math.columbia.edu/tag/09TG) in the Stacks Project.

**`AlgebraicGeometry.Space.quasicoherentDerivedComparison_isEquivalence_of_affineEtaleDerivedPushforwardSquareCommutes`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorEquivalence.lean, line 96](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorEquivalence.lean#L96). The attribute's comment: “equivalence clause”.

> Let `X` be a quasi-compact and quasi-separated algebraic space over `S`.  Suppose that for
> every étale morphism `j : V ⟶ W` with `W ⊆ X` a quasi-compact open and `V` affine, the right
> derived functor `Φ` of `j_* : QCoh(𝒪_V) ⥤ QCoh(𝒪_W)` fits into the commutative square
> `i_W ∘ Φ ≅ Rj_* ∘ i_V` (`AlgebraicGeometry.Space.ExistsAffineEtaleDerivedPushforwardSquare`).
> Then the comparison functor `i_X : D(QCoh(𝒪_X)) ⥤ D_QCoh(𝒪_X)` of Stacks 08F1 is an
> equivalence.

```lean
theorem quasicoherentDerivedComparison_isEquivalence_of_affineEtaleDerivedPushforwardSquareCommutes
    (hXqc : IsQuasiCompactSpace B S hS X.obj) (hXqs : IsAbsolutelyQuasiSeparated B S hS hZ X.obj)
    (h : ExistsAffineEtaleDerivedPushforwardSquare B S hS X.obj X.property) :
    (quasicoherentDerivedComparison B S hS X.obj X.property).IsEquivalence
```

**`AlgebraicGeometry.Space.derivedCoherator_isoInv`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorQuasiInverse.lean, line 379](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorQuasiInverse.lean#L379). The attribute's comment: “quasi-inverse clause, given the equivalence”.

> **[Stacks, Tag 09TG], quasi-inverse clause.**  Let `X` be an algebraic space whose comparison
> functor `i_X : D(QCoh(𝒪_X)) ⥤ D_QCoh(𝒪_X)` of Stacks 08F1 is an equivalence, and let `RQ_X` be
> any total right derived functor of a coherator `C_X` of `X`.  Then the quasi-inverse of `i_X` is
> `RQ_X` restricted to the complexes with quasi-coherent cohomology.
>
> `AlgebraicGeometry.Space.comparisonDerivedCoheratorAdjunction` exhibits that restriction as a
> right adjoint of `i_X`, the inverse of an equivalence is another, and a right adjoint is unique
> up to a unique natural isomorphism.
>
> This is the second clause of the conclusion of [Stacks, Tag 09TG], deduced from the first clause
> rather than from the tag's affine-étale hypothesis
> `AlgebraicGeometry.Space.AffineEtaleDerivedPushforwardCompatible`; the first clause — that the
> comparison functor is an equivalence — is the source's induction over the elementary
> distinguished squares of a quasi-compact, quasi-separated algebraic space, and is not proved
> here.

```lean
def derivedCoherator_isoInv
    [(quasicoherentDerivedComparison B S hS F hF).IsEquivalence] :
    (DerivedCategoryB.derivedCategoryB
        (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
          ((Stacks.SheafOfModules.Tensor.ringSheaf (smallEtaleRingedSite B S hS F hF).O)))).ι ⋙ RQ ≅
      (quasicoherentDerivedComparison B S hS F hF).inv
```

## Tag 08H1, a proposition

[Tag 08H1](https://stacks.math.columbia.edu/tag/08H1) in the Stacks Project.

**`AlgebraicGeometry.Space.quasicoherentDerivedComparison_isEquivalence_of_isAffineHom_diag`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorEquivalence.lean, line 135](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorEquivalence.lean#L135). The attribute's comment: “equivalence”.

> On a quasi-compact algebraic space with affine diagonal over `ℤ` the comparison functor
> `i_X : D(QCoh(𝒪_X)) ⥤ D_QCoh(𝒪_X)` of Stacks 08F1 is an equivalence.

```lean
theorem quasicoherentDerivedComparison_isEquivalence_of_isAffineHom_diag
    (hXqc : IsQuasiCompactSpace B S hS X.obj)
    (hXdiag : IsAffineHom B (⊤_ Scheme.{u}) hZ (diag (viewOverIntegers B S hS hZ X.obj))) :
    (quasicoherentDerivedComparison B S hS X.obj X.property).IsEquivalence
```

**`AlgebraicGeometry.Space.exists_equivalence_functor_eq_and_inverse_eq_derivedCoherator`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorEquivalence.lean, line 224](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedCoheratorEquivalence.lean#L224). The attribute's comment: “equivalence with quasi-inverse RQ\_X”.

> Let `X` be a quasi-compact algebraic space with affine diagonal over `ℤ`, `C_X` a coherator
> of `X` and `RQ_X` a total right derived functor of it.  Then the comparison functor
> `i_X : D(QCoh(𝒪_X)) ⥤ D_QCoh(𝒪_X)` of Stacks 08F1 is an equivalence with quasi-inverse `RQ_X`
> restricted to `D_QCoh(𝒪_X)`: there is an equivalence whose functor is `i_X` and whose inverse is
> `J ⋙ RQ_X`, for `J : D_QCoh(𝒪_X) ⥤ D(𝒪_X)` the inclusion.

```lean
theorem exists_equivalence_functor_eq_and_inverse_eq_derivedCoherator
    (hXqc : IsQuasiCompactSpace B S hS X.obj)
    (hXdiag : IsAffineHom B (⊤_ Scheme.{u}) hZ (diag (viewOverIntegers B S hS hZ X.obj)))
    (CF : Modules.{u, u} B S hS X.obj X.property ⥤ QuasicoherentSheaves.{u, u} B S hS X.obj
        X.property)
    (adjF : (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
      ((Stacks.SheafOfModules.Tensor.ringSheaf
          (smallEtaleRingedSite B S hS X.obj X.property).O))).ι ⊣ CF)
    [CF.Additive]
    (RQ : DerivedCategory (Modules.{u, u} B S hS X.obj X.property) ⥤
      DerivedCategory (QuasicoherentSheaves.{u, u} B S hS X.obj X.property))
    (RQUnit : CF.mapHomologicalComplex (ComplexShape.up ℤ) ⋙
        DerivedCategory.Q (C := QuasicoherentSheaves.{u, u} B S hS X.obj X.property) ⟶
      DerivedCategory.Q (C := Modules.{u, u} B S hS X.obj X.property) ⋙ RQ)
    [RQ.IsRightDerivedFunctor RQUnit
      (HomologicalComplex.quasiIso (Modules.{u, u} B S hS X.obj X.property) (ComplexShape.up ℤ))] :
    ∃ e : DerivedCategory (QuasicoherentSheaves.{u, u} B S hS X.obj X.property) ≌
        QuasicoherentDerivedCategory.{u, u} B S hS X.obj X.property,
      e.functor = quasicoherentDerivedComparison B S hS X.obj X.property ∧
        e.inverse =
          (DerivedCategoryB.derivedCategoryB
            (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
              ((Stacks.SheafOfModules.Tensor.ringSheaf
                (smallEtaleRingedSite B S hS X.obj X.property).O)))).ι ⋙ RQ
```

## Tag 0CSR, a lemma

[Tag 0CSR](https://stacks.math.columbia.edu/tag/0CSR) in the Stacks Project.

**`AlgebraicGeometry.Space.derivedQuasicoherentPushforwardSquare`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedPushforwardQuasicoherentSquareTag.lean, line 123](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/Perfect/DerivedPushforwardQuasicoherentSquareTag.lean#L123).

> **[Stacks, Tag 0CSR].**  Let `f : X ⟶ Y` be a morphism of algebraic spaces over a scheme `S`,
> with `X` and `Y` quasi-compact with affine diagonal over `ℤ`.  Let `Φ` be a right derived functor
> of `f_* : QCoh(𝒪_X) ⥤ QCoh(𝒪_Y)` with unit `αΦ`, and `Rf_*` a right derived functor of the
> direct image of all modules with unit `α`.  Then the square
>
> `D(QCoh(𝒪_X)) ⟶ D_QCoh(𝒪_X) ⟶^{Rf_*} D_QCoh(𝒪_Y)`,
> `D(QCoh(𝒪_X)) ⟶^{Φ} D(QCoh(𝒪_Y)) ⟶ D_QCoh(𝒪_Y)`
>
> commutes, its rows being the comparison functors of [Stacks, Tag 08F1]; it is stated after the
> fully faithful inclusion `D_QCoh(𝒪_Y) ⥤ D(𝒪_Y)`, as for [Stacks, Tag 08GY].
>
> `f_*` preserves quasi-coherence because `f` is quasi-compact and quasi-separated
> ([Stacks, Tag 03M9]), by
> `AlgebraicGeometry.Space.pushforwardPreservesQuasicoherence_of_isQuasiCompactWithAffineDiagonal`.
> The isomorphism is the canonical comparison of the two right derived functors.

```lean
def derivedQuasicoherentPushforwardSquare {X Y : AlgebraicSpaces B S hS} (f : X ⟶ Y)
    (hXqc : IsQuasiCompactSpace B S hS X.obj)
    (hXdiag : IsAffineHom B (⊤_ Scheme.{u}) hZ (diag (viewOverIntegers B S hS hZ X.obj)))
    (hYqc : IsQuasiCompactSpace B S hS Y.obj)
    (hYdiag : IsAffineHom B (⊤_ Scheme.{u}) hZ (diag (viewOverIntegers B S hS hZ Y.obj)))
    (Φ : DerivedCategory (QuasicoherentSheaves.{u, u} B S hS X.obj X.property) ⥤
      DerivedCategory (QuasicoherentSheaves.{u, u} B S hS Y.obj Y.property))
    (αΦ : (quasicoherentPushforward B S hS f
        (pushforwardPreservesQuasicoherence_of_isQuasiCompactWithAffineDiagonal B S hS hZ f
          ⟨hXqc, hXdiag⟩ ⟨hYqc, hYdiag⟩)).mapHomotopyCategory (ComplexShape.up ℤ) ⋙
      DerivedCategory.Qh ⟶ DerivedCategory.Qh ⋙ Φ)
    [Φ.IsRightDerivedFunctor αΦ
      (HomotopyCategory.quasiIso (QuasicoherentSheaves.{u, u} B S hS X.obj X.property)
          (ComplexShape.up ℤ))]
    (Rf : DerivedCategory (Modules.{u, u} B S hS X.obj X.property) ⥤
      DerivedCategory (Modules.{u, u} B S hS Y.obj Y.property))
    (α : (modulePushforward B S hS f).mapHomotopyCategory (ComplexShape.up ℤ) ⋙
      DerivedCategory.Qh ⟶ DerivedCategory.Qh ⋙ Rf)
    [Rf.IsRightDerivedFunctor α
      (HomotopyCategory.quasiIso (Modules.{u, u} B S hS X.obj X.property) (ComplexShape.up ℤ))] :
    Φ ⋙ quasicoherentDerivedComparisonSchemeUniverse B S hS Y.obj Y.property ⋙
        (DerivedCategoryB.derivedCategoryB
          (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
            (Stacks.SheafOfModules.Tensor.ringSheaf
                (smallEtaleRingedSite B S hS Y.obj Y.property).O))).ι ≅
      quasicoherentDerivedComparisonSchemeUniverse B S hS X.obj X.property ⋙
        (DerivedCategoryB.derivedCategoryB
          (SheafOfModules.isQuasicoherentOnSite.{u + 1, u, u, u}
            (Stacks.SheafOfModules.Tensor.ringSheaf
              (smallEtaleRingedSite B S hS X.obj X.property).O))).ι ⋙ Rf
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 75.11, Tag 08GX](https://stacks.math.columbia.edu/tag/08GX)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
