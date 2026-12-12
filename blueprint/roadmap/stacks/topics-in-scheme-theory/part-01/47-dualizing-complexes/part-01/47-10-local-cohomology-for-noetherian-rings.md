---
declaration: section
origin: cited
lean: Dualizing.compareTorsionFunctors, Dualizing.TorsionCounit.isIso_derivedPowerTorsionCounit_app, Dualizing.TorsionCounit.isEquivalence_powerTorsionComparison, Dualizing.TorsionCounit.isIso_compareTorsionFunctors_app, Stacks.Duality.supportLocalCohomology_torsion_higher, Stacks.Duality.supportLocalCohomology_quotient_zero, Stacks.Duality.idealLocalCohomology_zero_iso_torsion, Stacks.Duality.idealLocalCohomology_quotient_zero
statement: formalized
proof: formalized
---

# 47.10 Local cohomology for Noetherian rings

Section 47.10 of the Stacks Project, [Tag 0BJD](https://stacks.math.columbia.edu/tag/0BJD). 5 tags here are carried by 23 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 0A6U, an equation

[Tag 0A6U](https://stacks.math.columbia.edu/tag/0A6U) in the Stacks Project.

**`Dualizing.compareTorsionFunctors`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/LocalCohomologyDualizing/Basic.lean, line 159](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/LocalCohomologyDualizing/Basic.lean#L159).

> **Stacks 0A6U.** The canonical natural transformation from derived power torsion followed
> by the comparison functor to local cohomology with support in `V(I)`.

```lean
noncomputable def compareTorsionFunctors
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG) :
    (derivedPowerTorsion.{u, v} A I hI ⋙
      powerTorsionComparison.{u, max u v} A I hI) ⟶
      localCohomologyFunctor.{u, max u v} A I hI
```

## Tag 0955, a lemma

[Tag 0955](https://stacks.math.columbia.edu/tag/0955) in the Stacks Project.

**`Dualizing.TorsionCounit.isIso_derivedPowerTorsionCounit_app`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/ModelComparison/Noetherian.lean, line 430](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/ModelComparison/Noetherian.lean#L430). The attribute's comment: “part (1)”.

> **Stacks 0955, part (1).** Let `A` be a Noetherian ring and `I ⊆ A` a finitely generated
> ideal. The counit `RΓ_I(K) ⟶ K` of [Stacks, Tag 0A6L] is an isomorphism at every object `K` of
> `D(A)` whose cohomology modules are `I`-power torsion.
>
> The object is represented by a K-injective complex with injective terms, where the counit is the
> degreewise torsion inclusion.

```lean
theorem isIso_derivedPowerTorsionCounit_app
    (K : PowerTorsionDerivedCategory.{u, max u v} A I hI) :
    IsIso ((derivedPowerTorsionCounit.{u, v} A I hI).app K.obj)
```

**`Dualizing.TorsionCounit.isEquivalence_powerTorsionComparison`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/ModelComparison/Noetherian.lean, line 458](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/ModelComparison/Noetherian.lean#L458). The attribute's comment: “part (2)”.

> **Stacks 0955, part (2).** For a Noetherian ring the comparison functor
> `D(I^∞-torsion) ⥤ D_{I^∞-torsion}(A)` of [Stacks, Tag 0A6N] is an equivalence.

```lean
theorem isEquivalence_powerTorsionComparison :
    (powerTorsionComparison.{u, max u v} A I hI).IsEquivalence
```

**`Dualizing.TorsionCounit.isIso_compareTorsionFunctors_app`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/ModelComparison/Noetherian.lean, line 549](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/ModelComparison/Noetherian.lean#L549). The attribute's comment: “part (3)”.

> **Stacks 0955, part (3).** Let `A` be a Noetherian ring and `I ⊆ A` a finitely generated
> ideal. The comparison `RΓ_I ⟶ RΓ_Z` of [Stacks, Tag 0A6U] is an isomorphism at every object of
> `D(A)`, with no torsion or boundedness hypothesis.
>
> Evaluate the naturality square of the comparison at the local cohomology counit
> `c : ι(RΓ_Z(K)) ⟶ K`. Its source has `I`-power-torsion cohomology, so the comparison is
> invertible there by part (1); `RΓ_Z(c)` is invertible because `RΓ_Z` is a coreflection; and
> `RΓ_I(c)` is invertible because the counit is universal among morphisms from torsion objects.

```lean
theorem isIso_compareTorsionFunctors_app
    (K : DerivedCategory (ModuleCat.{max u v} A)) :
    IsIso ((compareTorsionFunctors.{u, v} A I hI).app K)
```

## Tag 0AW0, a lemma

[Tag 0AW0](https://stacks.math.columbia.edu/tag/0AW0) in the Stacks Project.

**`Stacks.Duality.supportLocalCohomology_torsion_higher`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Duality/DivideByTorsion.lean, line 155](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Duality/DivideByTorsion.lean#L155). The attribute's comment: “part (2), higher cohomology of the torsion submodule”.

> **Stacks 0AW0, part (2).** Higher local cohomology with support in `V(I)` of torsion
> vanishes: `H^p_Z(M[I^∞]) = 0` for `p > 0`.

```lean
theorem supportLocalCohomology_torsion_higher
    (A : Type u) [CommRing A]
    (I : Ideal A) (hI : I.FG) (M : ModuleCat.{max u v} A)
    (p : ℤ) (hp : 0 < p) :
    IsZero ((supportLocalCohomology.{u, v} A I hI p).obj
      (ModuleCat.of A (Ideal.primaryComponent M I)))
```

**`Stacks.Duality.supportLocalCohomology_quotient_zero`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Duality/DivideByTorsion.lean, line 325](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Duality/DivideByTorsion.lean#L325). The attribute's comment: “part (2), degree zero”.

> **Stacks 0AW0, part (2).** Quotienting by `I`-power torsion kills zeroth local cohomology
> with support in `V(I)`: `H^0_Z(M/M[I^∞]) = 0`.

```lean
theorem supportLocalCohomology_quotient_zero
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{max u v} A) :
    IsZero ((supportLocalCohomology.{u, v} A I hI 0).obj
      (ModuleCat.of A (M ⧸ Ideal.primaryComponent M I)))
```

**`Stacks.Duality.idealLocalCohomology_zero_iso_torsion`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 299](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L299). The attribute's comment: “H^0\_I is the torsion submodule”.

> **Stacks 0AW0.** The zeroth local cohomology `H^0_I(M)` of `M` for the `I`-power torsion
> theory is the `I`-power-torsion submodule `M[I^∞]` of `M`, by an isomorphism compatible with
> the canonical map of `H^0_I(M)` into `M`.

```lean
theorem idealLocalCohomology_zero_iso_torsion
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{max u v} A) :
    ∃ e : (idealLocalCohomology.{u, v} A I hI 0).obj M ≅
        ModuleCat.of A (Ideal.primaryComponent M I),
      e.hom ≫ ModuleCat.ofHom (Submodule.subtype (Ideal.primaryComponent M I)) =
        idealLocalCohomologyToModule.{u, v} A I hI M
```

**`Stacks.Duality.idealLocalCohomology_quotient_zero`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 326](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L326). The attribute's comment: “part (1), degree zero”.

> **Stacks 0AW0, part (1).** Quotienting by the `I`-power-torsion submodule kills the zeroth
> local cohomology for the `I`-power torsion theory: `H^0_I(M/M[I^∞]) = 0`.

```lean
theorem idealLocalCohomology_quotient_zero
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{max u v} A) :
    IsZero ((idealLocalCohomology.{u, v} A I hI 0).obj
      (ModuleCat.of A (M ⧸ Ideal.primaryComponent M I)))
```

**`Stacks.Duality.idealLocalCohomology_torsion_higher`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 346](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L346). The attribute's comment: “part (1), higher cohomology of the torsion submodule”.

> **Stacks 0AW0, part (1).** Over a Noetherian ring the higher local cohomology of the
> `I`-power-torsion submodule vanishes for the `I`-power torsion theory:
> `H^p_I(M[I^∞]) = 0` for `p > 0`.
>
> The source states this for an arbitrary ring. The Noetherian hypothesis added here cannot be
> removed: for a finitely generated ideal of a non-Noetherian ring the assertion is false, by
> part (3) of [Stacks, Tag 0A6P]; the counterexample is
> `Stacks.Duality.exists_not_isZero_idealLocalCohomology_primaryComponent`.

```lean
theorem idealLocalCohomology_torsion_higher
    (A : Type u) [CommRing A] [IsNoetherianRing A]
    (I : Ideal A) (hI : I.FG) (M : ModuleCat.{max u v} A)
    (p : ℤ) (hp : 0 < p) :
    IsZero ((idealLocalCohomology.{u, v} A I hI p).obj
      (ModuleCat.of A (Ideal.primaryComponent M I)))
```

**`Stacks.Duality.idealLocalCohomology_quotient_map_higher`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 376](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L376). The attribute's comment: “part (1), higher cohomology of the quotient”.

> **Stacks 0AW0, part (1).** Over a Noetherian ring the quotient map `M ⟶ M/M[I^∞]` induces
> an isomorphism `H^p_I(M) ≅ H^p_I(M/M[I^∞])` in every positive degree.
>
> The source states this for an arbitrary ring. The Noetherian hypothesis added here cannot be
> removed: taking an `I`-power-torsion `M`, so that `M/M[I^∞] = 0`, turns the assertion into the
> vanishing of `Stacks.Duality.idealLocalCohomology_torsion_higher`, which part (3) of
> [Stacks, Tag 0A6P] refutes over a non-Noetherian ring; the counterexample is
> `Stacks.Duality.exists_not_isIso_idealLocalCohomology_map_mkQ`.

```lean
theorem idealLocalCohomology_quotient_map_higher
    (A : Type u) [CommRing A] [IsNoetherianRing A]
    (I : Ideal A) (hI : I.FG) (M : ModuleCat.{max u v} A)
    (p : ℤ) (hp : 0 < p) :
    IsIso ((idealLocalCohomology.{u, v} A I hI p).map
      (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))
```

**`Stacks.Duality.supportLocalCohomology_quotient_map_higher`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 423](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L423). The attribute's comment: “part (2), higher cohomology of the quotient”.

> **Stacks 0AW0, part (2).** The quotient map `M ⟶ M/M[I^∞]` induces an isomorphism
> `H^p_Z(M) ≅ H^p_Z(M/M[I^∞])` in every positive degree.

```lean
theorem supportLocalCohomology_quotient_map_higher
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{max u v} A) (p : ℤ) (hp : 0 < p) :
    IsIso ((supportLocalCohomology.{u, v} A I hI p).map
      (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))
```

**`Stacks.Duality.idealLocalCohomology_zero_iso_supportLocalCohomology_zero`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 442](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L442). The attribute's comment: “H^0\_I = H^0\_Z”.

> **Stacks 0AW0.** For a finitely generated ideal `I` and `Z = V(I)` the two zeroth local
> cohomology modules agree, `H^0_I(M) = H^0_Z(M)`, compatibly with their canonical maps down
> to `M`; the common value is the `I`-power-torsion submodule `M[I^∞]`.

```lean
theorem idealLocalCohomology_zero_iso_supportLocalCohomology_zero
    (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{max u v} A) :
    ∃ e : (idealLocalCohomology.{u, v} A I hI 0).obj M ≅
        (supportLocalCohomology.{u, v} A I hI 0).obj M,
      e.hom ≫ supportLocalCohomologyToModule.{u, v} A I hI M =
        idealLocalCohomologyToModule.{u, v} A I hI M
```

**`Stacks.Duality.localCohomology_divide_by_torsion`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean, line 477](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotient.lean#L477). The attribute's comment: “the preamble and both parts conjoined, over a Noetherian ring”.

> **Stacks 0AW0, the preamble and both parts.** Let `A` be a ring, let `I ⊆ A` be a finitely
> generated ideal, let `M` be an `A`-module and let `Z = V(I)`. Then `H^0_I(M) = H^0_Z(M)`; the
> common value `N` is the `I`-power-torsion submodule `M[I^∞]`, both identifications being
> compatible with the canonical maps down to `M`; and, writing `M' = M/N`,
>
> 1. `H^0_I(M') = 0`, `H^p_I(M) = H^p_I(M')` and `H^p_I(N) = 0` for all `p > 0`;
> 2. `H^0_Z(M') = 0`, `H^p_Z(M) = H^p_Z(M')` and `H^p_Z(N) = 0` for all `p > 0`.
>
> The two higher-degree clauses of part (1) carry the hypothesis that `A` is Noetherian, which
> the source does not have, so this conjunction carries it too. That hypothesis cannot be dropped:
> part (3) of [Stacks, Tag 0A6P] refutes those two clauses for a finitely generated ideal of a
> non-Noetherian ring, by the argument in the module docstring. Everything else here — the
> preamble and the whole of part (2) — holds over an arbitrary ring, and is stated that way by the
> eight declarations this conjoins, each of which carries the tag for its own clause; they are
> listed in the module docstring and in that of
> `StacksFrontier.AlgebraicGeometry.Duality.DivideByTorsion`. The same statement over an arbitrary
> ring, with the Noetherian hypothesis attached to those two clauses alone, conjoined with the
> counterexamples to them, is
> `Stacks.Duality.localCohomology_divide_by_torsion_corrected_and_counterexample`.

```lean
theorem localCohomology_divide_by_torsion
    (A : Type u) [CommRing A] [IsNoetherianRing A] (I : Ideal A) (hI : I.FG)
    (M : ModuleCat.{max u v} A) :
    (∃ e : (idealLocalCohomology.{u, v} A I hI 0).obj M ≅
        (supportLocalCohomology.{u, v} A I hI 0).obj M,
      e.hom ≫ supportLocalCohomologyToModule.{u, v} A I hI M =
        idealLocalCohomologyToModule.{u, v} A I hI M) ∧
    (∃ e : (idealLocalCohomology.{u, v} A I hI 0).obj M ≅
        ModuleCat.of A (Ideal.primaryComponent M I),
      e.hom ≫ ModuleCat.ofHom (Submodule.subtype (Ideal.primaryComponent M I)) =
        idealLocalCohomologyToModule.{u, v} A I hI M) ∧
    (IsZero ((idealLocalCohomology.{u, v} A I hI 0).obj
          (ModuleCat.of A (M ⧸ Ideal.primaryComponent M I))) ∧
        (∀ p : ℤ, 0 < p → IsIso ((idealLocalCohomology.{u, v} A I hI p).map
          (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))) ∧
        ∀ p : ℤ, 0 < p → IsZero ((idealLocalCohomology.{u, v} A I hI p).obj
          (ModuleCat.of A (Ideal.primaryComponent M I)))) ∧
      (IsZero ((supportLocalCohomology.{u, v} A I hI 0).obj
          (ModuleCat.of A (M ⧸ Ideal.primaryComponent M I))) ∧
        (∀ p : ℤ, 0 < p → IsIso ((supportLocalCohomology.{u, v} A I hI p).map
          (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))) ∧
        ∀ p : ℤ, 0 < p → IsZero ((supportLocalCohomology.{u, v} A I hI p).obj
          (ModuleCat.of A (Ideal.primaryComponent M I))))
```

**`Stacks.Duality.exists_not_isZero_idealLocalCohomology_primaryComponent`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotientCounterexample.lean, line 330](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotientCounterexample.lean#L330). The attribute's comment: “counterexample to part (1), higher cohomology of the torsion submodule, over a non-Noetherian ring”.

> **Stacks 0AW0, part (1), the printed clause `H^p_I(N) = 0` is false.** There are a ring `A`,
> a finitely generated (indeed principal) ideal `I`, a module `M` and a degree `p > 0` with
> `H^p_I(M[I^∞]) ≠ 0`. The ring is necessarily not Noetherian, by
> `Stacks.Duality.idealLocalCohomology_torsion_higher`.

```lean
theorem exists_not_isZero_idealLocalCohomology_primaryComponent :
    ∃ (A : Type) (_ : CommRing A) (I : Ideal A) (hI : I.FG) (M : ModuleCat.{0} A) (p : ℤ),
      0 < p ∧ ¬ IsZero ((idealLocalCohomology.{0, 0} A I hI p).obj
        (ModuleCat.of A (Ideal.primaryComponent M I)))
```

**`Stacks.Duality.exists_not_isIso_idealLocalCohomology_map_mkQ`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotientCounterexample.lean, line 350](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotientCounterexample.lean#L350). The attribute's comment: “counterexample to part (1), higher cohomology of the quotient, over a non-Noetherian ring”.

> **Stacks 0AW0, part (1), the printed clause `H^p_I(M) = H^p_I(M/M[I^∞])` is false.** There
> are a ring `A`, a finitely generated (indeed principal) ideal `I`, a module `M` and a degree
> `p > 0` for which the quotient map `M ⟶ M/M[I^∞]` does not induce an isomorphism on `H^p_I`.
> The ring is necessarily not Noetherian, by
> `Stacks.Duality.idealLocalCohomology_quotient_map_higher`.

```lean
theorem exists_not_isIso_idealLocalCohomology_map_mkQ :
    ∃ (A : Type) (_ : CommRing A) (I : Ideal A) (hI : I.FG) (M : ModuleCat.{0} A) (p : ℤ),
      0 < p ∧ ¬ IsIso ((idealLocalCohomology.{0, 0} A I hI p).map
        (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))
```

**`Stacks.Duality.localCohomology_divide_by_torsion_corrected_and_counterexample`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/TorsionQuotientCounterexample.lean, line 394](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/TorsionQuotientCounterexample.lean#L394). The attribute's comment: “the statement with part (1) in positive degrees over a Noetherian ring, and counterexamples to part (1) in positive degrees over a non-Noetherian ring”.

> **Stacks 0AW0, corrected, with the counterexample to the printed form.** Let `A` be a ring,
> `I ⊆ A` a finitely generated ideal, `M` an `A`-module and `Z = V(I)`. Then
> `H^0_I(M) = H^0_Z(M)`, the common value `N` being the `I`-power-torsion submodule `M[I^∞]`
> (both identifications compatible with the canonical maps down to `M`), and, writing
> `M' = M/N`,
>
> 1. `H^0_I(M') = 0`, and, when `A` is Noetherian, `H^p_I(M) = H^p_I(M')` and `H^p_I(N) = 0`
>    for all `p > 0`;
> 2. `H^0_Z(M') = 0`, `H^p_Z(M) = H^p_Z(M')` and `H^p_Z(N) = 0` for all `p > 0`.
>
> The source states the two positive-degree assertions of part (1) for every ring. They fail in
> that generality: the last two conjuncts exhibit a ring, a principal ideal, a module and a
> positive degree for which `H^p_I(M[I^∞]) ≠ 0`, and likewise one for which the quotient map
> `M ⟶ M/M[I^∞]` is not an isomorphism on `H^p_I`. Everything else is stated, and holds, over an
> arbitrary ring.

```lean
theorem localCohomology_divide_by_torsion_corrected_and_counterexample :
    (∀ (A : Type u) [CommRing A] (I : Ideal A) (hI : I.FG) (M : ModuleCat.{max u v} A),
      (∃ e : (idealLocalCohomology.{u, v} A I hI 0).obj M ≅
          (supportLocalCohomology.{u, v} A I hI 0).obj M,
        e.hom ≫ supportLocalCohomologyToModule.{u, v} A I hI M =
          idealLocalCohomologyToModule.{u, v} A I hI M) ∧
      (∃ e : (idealLocalCohomology.{u, v} A I hI 0).obj M ≅
          ModuleCat.of A (Ideal.primaryComponent M I),
        e.hom ≫ ModuleCat.ofHom (Submodule.subtype (Ideal.primaryComponent M I)) =
          idealLocalCohomologyToModule.{u, v} A I hI M) ∧
      (IsZero ((idealLocalCohomology.{u, v} A I hI 0).obj
            (ModuleCat.of A (M ⧸ Ideal.primaryComponent M I))) ∧
        (IsNoetherianRing A →
          (∀ p : ℤ, 0 < p → IsIso ((idealLocalCohomology.{u, v} A I hI p).map
            (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))) ∧
          ∀ p : ℤ, 0 < p → IsZero ((idealLocalCohomology.{u, v} A I hI p).obj
            (ModuleCat.of A (Ideal.primaryComponent M I))))) ∧
      (IsZero ((supportLocalCohomology.{u, v} A I hI 0).obj
            (ModuleCat.of A (M ⧸ Ideal.primaryComponent M I))) ∧
        (∀ p : ℤ, 0 < p → IsIso ((supportLocalCohomology.{u, v} A I hI p).map
          (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ))) ∧
        ∀ p : ℤ, 0 < p → IsZero ((supportLocalCohomology.{u, v} A I hI p).obj
          (ModuleCat.of A (Ideal.primaryComponent M I))))) ∧
    (∃ (A : Type) (_ : CommRing A) (I : Ideal A) (hI : I.FG) (M : ModuleCat.{0} A) (p : ℤ),
      0 < p ∧ ¬ IsZero ((idealLocalCohomology.{0, 0} A I hI p).obj
        (ModuleCat.of A (Ideal.primaryComponent M I)))) ∧
    (∃ (A : Type) (_ : CommRing A) (I : Ideal A) (hI : I.FG) (M : ModuleCat.{0} A) (p : ℤ),
      0 < p ∧ ¬ IsIso ((idealLocalCohomology.{0, 0} A I hI p).map
        (ModuleCat.ofHom (Ideal.primaryComponent M I).mkQ)))
```

## Tag 0956, a lemma

[Tag 0956](https://stacks.math.columbia.edu/tag/0956) in the Stacks Project.

**`Stacks.LocalCohomology.extendedCechComparison`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/ModelComparison/ExtendedCech.lean, line 157](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/ModelComparison/ExtendedCech.lean#L157).

> **Stacks 0956.** Let `A` be a Noetherian ring, let `I = (f₁, …, f_r)` be an ideal of `A` and
> let `Z = V(I)`. For every `A`-module `M` there are canonical isomorphisms
> `RΓ_I(M) ≅ C^•(f₁, …, f_r; M) ≅ RΓ_Z(M)` in `D(A)`, the middle term being the extended
> alternating Čech complex; the first carries the Čech augmentation to the structure map of
> `RΓ_I(M)` and the second carries the local-cohomology counit back to the Čech augmentation,
> which is what makes the pair canonical.

```lean
def extendedCechComparison (A : Type u) [CommRing A] [IsNoetherianRing A] (I : Ideal A)
    {r : ℕ} (f : Fin r → A) (hIf : Ideal.span (Set.range f) = I)
    (M : ModuleCat.{max u v} A) :
    { e : (derivedPowerTorsionObj.{u, v} A I (Ideal.fg_of_isNoetherianRing I) M ≅
              extendedCechObject f M) ×
            (extendedCechObject f M ≅
              (localCohomologyOnModules.{u, max u v} A I
                (Ideal.fg_of_isNoetherianRing I)).obj M) //
        e.1.hom ≫ extendedCechAugmentationHom f M =
            derivedPowerTorsionObjCounit.{u, v} A I (Ideal.fg_of_isNoetherianRing I) M ∧
          e.2.hom ≫ (Dualizing.localCohomologyAdjunction A I
              (Ideal.fg_of_isNoetherianRing I)).counit.app
                ((DerivedCategory.singleFunctor (ModuleCat.{max u v} A) 0).obj M) =
            extendedCechAugmentationHom f M }
```

## Tag 0957, a lemma

[Tag 0957](https://stacks.math.columbia.edu/tag/0957) in the Stacks Project.

**`Dualizing.localCohomologyOfRingBaseChangeIso`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRings.lean, line 86](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRings.lean#L86). The attribute's comment: “base change on regular modules”.

> **Stacks 0957.** Local cohomology of the regular module commutes with derived extension of
> scalars along a homomorphism of commutative rings, for a finitely generated ideal.

```lean
def localCohomologyOfRingBaseChangeIso (A B : Type uA) [CommRing A] [CommRing B]
    (f : A →+* B) (I : Ideal A) (hI : I.FG) :
    (derivedExtensionScalarsGeneral.{uA, 0, uA} f).functor.obj (localCohomologyOfRing A I hI) ≅
      localCohomologyOfRing B (I.map f) (hI.map f)
```

**`Dualizing.localCohomologyOfRingLiftedBaseChangeIso`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRings.lean, line 129](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRings.lean#L129). The attribute's comment: “base change across universes”.

> **Stacks 0957.** The change-of-rings isomorphism for local cohomology of the regular module,
> for two rings in independent universes, after transporting both regular modules into a common
> module universe.

```lean
def localCohomologyOfRingLiftedBaseChangeIso (A : Type uA) (B : Type uB) [CommRing A]
    [CommRing B] (f : A →+* B) (I : Ideal A) (hI : I.FG) :
    (derivedExtensionScalarsGeneral.{uA, max uA uB, uB} f).functor.obj
        (localCohomologyOfRingLifted.{uA, max uA uB} A I hI) ≅
      localCohomologyOfRingLifted.{uB, max uA uB} B (I.map f) (hI.map f)
```

**`Dualizing.derivedPowerTorsionOfRingBaseChangeIsoLocalCohomology`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean, line 142](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean#L142). The attribute's comment: “first equality: RΓ\_I(A) ⊗ᴸ B = RΓ\_Z(A) ⊗ᴸ B”.

> **Stacks 0957, the first equality.** `RΓ_I(A) ⊗ᴸ_A B ≅ RΓ_Z(A) ⊗ᴸ_A B`: derived extension of
> scalars applied to the identification of the two torsion models over the Noetherian ring `A`.

```lean
def derivedPowerTorsionOfRingBaseChangeIsoLocalCohomology (A B : Type uA) [CommRing A]
    [CommRing B] [IsNoetherianRing A] (f : A →+* B) (I : Ideal A) (hI : I.FG) :
    (derivedExtensionScalarsGeneral.{uA, 0, uA} f).functor.obj
        (derivedPowerTorsionOfRing A I hI) ≅
      (derivedExtensionScalarsGeneral.{uA, 0, uA} f).functor.obj
        (localCohomologyOfRing A I hI)
```

**`Dualizing.localCohomologyOfRingIsoDerivedPowerTorsionOfRing`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean, line 155](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean#L155). The attribute's comment: “last equality: RΓ\_Y(B) = RΓ\_\{IB}(B)”.

> **Stacks 0957, the last equality.** `RΓ_Y(B) ≅ RΓ_{IB}(B)` for `Y = V(IB)`: the
> identification of the two torsion models over the Noetherian ring `B`, read backwards at the
> ideal `IB = Ideal.map f I`.

```lean
def localCohomologyOfRingIsoDerivedPowerTorsionOfRing (A B : Type uA) [CommRing A] [CommRing B]
    [IsNoetherianRing B] (f : A →+* B) (I : Ideal A) (hI : I.FG) :
    localCohomologyOfRing B (I.map f) (hI.map f) ≅
      derivedPowerTorsionOfRing B (I.map f) (hI.map f)
```

**`Dualizing.derivedPowerTorsionOfRingBaseChangeIso`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean, line 169](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean#L169). The attribute's comment: “the four-term chain, composed, for two rings in one universe”.

> **Stacks 0957, the whole chain.** For a homomorphism `f : A → B` of Noetherian rings and a
> finitely generated ideal `I ⊆ A`, there is an isomorphism
> `RΓ_I(A) ⊗ᴸ_A B ≅ RΓ_{IB}(B)` in `D(B)`, obtained by composing the three isomorphisms of the
> source: the first equality, the change-of-rings isomorphism
> `Dualizing.localCohomologyOfRingBaseChangeIso`, and the last equality.

```lean
def derivedPowerTorsionOfRingBaseChangeIso (A B : Type uA) [CommRing A] [CommRing B]
    [IsNoetherianRing A] [IsNoetherianRing B] (f : A →+* B) (I : Ideal A) (hI : I.FG) :
    (derivedExtensionScalarsGeneral.{uA, 0, uA} f).functor.obj
        (derivedPowerTorsionOfRing A I hI) ≅
      derivedPowerTorsionOfRing B (I.map f) (hI.map f)
```

**`Dualizing.derivedPowerTorsionOfRingLiftedBaseChangeIso`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean, line 181](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/ChangeOfRingsTorsion.lean#L181). The attribute's comment: “the four-term chain, composed, across universes”.

> **Stacks 0957, the whole chain, for two rings in independent universes**, after transporting
> both regular modules into a common module universe.

```lean
def derivedPowerTorsionOfRingLiftedBaseChangeIso (A : Type uA) (B : Type uB) [CommRing A]
    [CommRing B] [IsNoetherianRing A] [IsNoetherianRing B] (f : A →+* B) (I : Ideal A)
    (hI : I.FG) :
    (derivedExtensionScalarsGeneral.{uA, max uA uB, uB} f).functor.obj
        (derivedPowerTorsionOfRingLifted.{uA, max uA uB} A I hI) ≅
      derivedPowerTorsionOfRingLifted.{uB, max uA uB} B (I.map f) (hI.map f)
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 47.10, Tag 0BJD](https://stacks.math.columbia.edu/tag/0BJD)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
