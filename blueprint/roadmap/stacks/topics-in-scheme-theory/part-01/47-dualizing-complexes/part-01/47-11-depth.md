---
declaration: section
origin: cited
lean: ModuleCat.subsingleton_ext_of_lt_ideal_depth, Module.subsingleton_ext_of_lt_depth, Stacks.LocalCohomology.depth_eq_sInf_nontrivial_localCohomologyWithSupportIn, Stacks.LocalCohomology.depth_eq_sInf_nontrivial_ext_and_localCohomology_and_subsingleton_ext, Module.depth_eq_sInf_nontrivial_ext, Module.min_depth_le_depth_of_exact, Module.depth_quotSMulTop_succ_eq_depth_and_exists_isRegular_append, Dualizing.supportDim_quotient_add_depth_eq_supportDim
statement: formalized
proof: formalized
---

# 47.11 Depth

Section 47.11 of the Stacks Project, [Tag 0AVY](https://stacks.math.columbia.edu/tag/0AVY). 5 tags here are carried by 6 declarations of the repository (all in StacksFrontier) and 3 registered declarations, quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 0AVZ, a lemma

[Tag 0AVZ](https://stacks.math.columbia.edu/tag/0AVZ) in the Stacks Project.

**`ModuleCat.subsingleton_ext_of_lt_ideal_depth`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/DepthLemmas/Ext.lean, line 131](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/DepthLemmas/Ext.lean#L131). The attribute's comment: “Ext vanishing below depth for modules annihilated by an ideal power”. References: EGA 0 (16.4.4), “Ext^i(k”; SGA 2 III (2.2), “Clause (a), special case”; SGA 2 III (2.4), “(4)⇒(2)”; SGA 2 III (2.8), “Ext^i(k”; SGA 2 IV (5.3), “Ext^i\_A(k, special case”.

> `Ext^i_R(N, M)` vanishes below the `I`-depth of `M` for **every** finite module `N`
> annihilated by a power of `I`, not just for `N = R ⧸ I`: a power of `I` annihilating `N` forces
> the support of `N` into `V(I)`, and Rees' theorem turns the vanishing of `Ext^j_R(R/I, M)` below
> the depth into an `M`-regular sequence in `I` long enough to kill `Ext^i_R(N, M)`.

```lean
theorem ModuleCat.subsingleton_ext_of_lt_ideal_depth [IsNoetherianRing R] [Small.{v} R]
    (I : Ideal R) (M N : ModuleCat.{v} R) [Module.Finite R M] [Module.Finite R N]
    (hIM : I • (⊤ : Submodule R M) ≠ ⊤) {k : ℕ} (hk : I ^ k ≤ Module.annihilator R N) {i : ℕ}
    (hi : (i : ℕ∞) < Module.depth R I M) :
    Subsingleton (Ext N M i)
```

**`Module.subsingleton_ext_of_lt_depth`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/DepthVanishing/DepthEqLocalCohomology.lean, line 79](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/DepthVanishing/DepthEqLocalCohomology.lean#L79). The attribute's comment: “Ext vanishing below depth for modules annihilated by an ideal power”. References: SGA 2 III (2.2), “(a), Noetherian f.g.”; SGA 2 IV (5.3), “Ext^i(M,A)=0 for i`<`n”; SGA 2 III (3.3), “affine (iv)⇒(v)”.

> Ext from a finite module annihilated by a power of `I` vanishes below the `I`-depth.

```lean
theorem subsingleton_ext_of_lt_depth
    (R : Type u) [CommRing R] [IsNoetherianRing R] [Small.{v} R]
    (I : Ideal R) (M N : ModuleCat.{v} R)
    [Module.Finite R M] [Module.Finite R N]
    (hIM : I • (⊤ : Submodule R M) ≠ ⊤)
    (hN : ∃ n : ℕ, I ^ n ≤ Module.annihilator R N)
    (i : ℕ) (hi : (i : ℕ∞) < Module.depth R I M) :
    Subsingleton (Ext N M i)
```

**`Stacks.LocalCohomology.depth_eq_sInf_nontrivial_localCohomologyWithSupportIn`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/DepthVanishing/DepthEqLocalCohomology.lean, line 417](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/DepthVanishing/DepthEqLocalCohomology.lean#L417). The attribute's comment: “equality of depth and the first nonzero local-cohomology degree”.

> Depth is the first degree with nonzero local cohomology supported on `V(I)`.

```lean
theorem depth_eq_sInf_nontrivial_localCohomologyWithSupportIn
    (R : Type u) [CommRing R] [IsNoetherianRing R]
    (I : Ideal R) (M : ModuleCat.{max u v} R) [Module.Finite R M]
    (hIM : I • (⊤ : Submodule R M) ≠ ⊤) :
    Module.depth R I M =
      sInf {n : ℕ∞ | ∃ i : ℕ, n = (i : ℕ∞) ∧
      Nontrivial
          (localCohomologyWithSupportIn
            R (PrimeSpectrum.zeroLocus (I : Set R))
              ((DerivedCategory.singleFunctor (ModuleCat.{max u v} R) 0).obj M)
              (i : ℤ))}
```

**`Stacks.LocalCohomology.depth_eq_sInf_nontrivial_ext_and_localCohomology_and_subsingleton_ext`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/LocalCohomology/DepthVanishing/DepthEqLocalCohomology.lean, line 576](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/LocalCohomology/DepthVanishing/DepthEqLocalCohomology.lean#L576). The attribute's comment: “the three-way equality and the moreover clause conjoined, with the local cohomology of the third quantity in the RΓ\_\{V(I)} model”. References: SGA 2 III (2.3), “special case”; SGA 2 III (2.4), “(2)⇔(4)”; SGA 2 IV (5.3), “Ext^i\_A(k, special case”; SGA 2 VII (1.2), “(i) ⇔ (iii)”.

> Let `R` be a Noetherian ring, `I ⊆ R` an ideal and `M` a finite
> `R`-module with `IM ≠ M`. Then the three integers of the source are equal — `depth_I(M)`, the
> least `i` with `Ext^i_R(R/I, M) ≠ 0`, and the least `i` with `H^i_{V(I)}(M) ≠ 0`, each of the
> last two read as an infimum in `ℕ∞` — and moreover `Ext^i_R(N, M) = 0` for every `i` below
> `depth_I(M)` and every finite `R`-module `N` annihilated by a power of `I`.
>
> The source's `H^i_I(M)`, the cohomology of derived `I`-power torsion, is `H^i_{V(I)}(M)` here:
> the two agree because `R` is Noetherian, by
> `Stacks.LocalCohomology.isIso_compareSectionsWithSupportLocalCohomology_app`
> ([Stacks, Tag 0955]).

```lean
theorem depth_eq_sInf_nontrivial_ext_and_localCohomology_and_subsingleton_ext
    (R : Type u) [CommRing R] [IsNoetherianRing R]
    (I : Ideal R) (M : ModuleCat.{u} R) [Module.Finite R M]
    (hIM : I • (⊤ : Submodule R M) ≠ ⊤) :
    Module.depth R I M =
        sInf {n : ℕ∞ | ∃ i : ℕ, n = (i : ℕ∞) ∧
          Nontrivial (Abelian.Ext (ModuleCat.of R (Shrink.{u} (R ⧸ I))) M i)} ∧
      Module.depth R I M =
        sInf {n : ℕ∞ | ∃ i : ℕ, n = (i : ℕ∞) ∧
          Nontrivial (localCohomologyWithSupportIn R (PrimeSpectrum.zeroLocus (I : Set R))
            ((DerivedCategory.singleFunctor (ModuleCat.{u} R) 0).obj M) (i : ℤ))} ∧
      ∀ (N : ModuleCat.{u} R) [Module.Finite R N], (∃ k : ℕ, I ^ k ≤ Module.annihilator R N) →
        ∀ i : ℕ, (i : ℕ∞) < Module.depth R I M → Subsingleton (Abelian.Ext N M i)
```

Declarations registered for the tag:

- [`Module.depth_eq_sInf_nontrivial_ext`](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/DepthLemmas/Ext.lean#L152), declared in the repository, registered with `add_to_stacks` in [StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/Depth.lean, line 197](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/LocalCohomologyNoetherian/Depth.lean#L197) (StacksFrontier): “equality of depth and the first nonzero Ext degree”.

## Tag 0BUV, a lemma

[Tag 0BUV](https://stacks.math.columbia.edu/tag/0BUV) in the Stacks Project.

Declarations registered for the tag:

- [`Module.min_depth_le_depth_of_exact`](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Depth/ShortExact.lean#L280), declared in the repository, registered with `add_to_stacks` in [StacksFrontier/RingTheory/Dualizing/Depth.lean, line 313](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/Depth.lean#L313) (StacksFrontier): “middle\_depth\_bound, quotient\_depth\_bound and submodule\_depth\_bound: the three conjuncts of this inequality”.

## Tag 0BUW, a lemma

[Tag 0BUW](https://stacks.math.columbia.edu/tag/0BUW) in the Stacks Project.

Declarations registered for the tag:

- [`Module.depth_quotSMulTop_succ_eq_depth_and_exists_isRegular_append`](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Depth/Criteria.lean#L613), declared in the repository, registered with `add_to_stacks` in [StacksFrontier/RingTheory/Dualizing/Depth.lean, line 318](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/Depth.lean#L318) (StacksFrontier).

## Tag 0BUX, a lemma

[Tag 0BUX](https://stacks.math.columbia.edu/tag/0BUX) in the Stacks Project.

**`Dualizing.supportDim_quotient_add_depth_eq_supportDim`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/Depth.lean, line 187](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/Depth.lean#L187). References: EGA 0 (16.5.9), “r = depth\_p(M)”.

> **Stacks Project, Tag 0BUX.** The depth of a finite Cohen--Macaulay module
> along a proper ideal is the drop in the dimension of its support on passing to
> the quotient by that ideal.

```lean
theorem supportDim_quotient_add_depth_eq_supportDim
    {R M : Type*} [CommRing R] [IsNoetherianRing R] [IsLocalRing R]
    [AddCommGroup M] [Module R M] [Module.Finite R M]
    (I : Ideal R) (hI : I ≠ ⊤) (hM : Module.IsCohenMacaulayAtMaximalIdeal R M) :
    Module.supportDim R (M ⧸ I • (⊤ : Submodule R M)) +
        (Module.depth R I M : WithBot ℕ∞) =
      Module.supportDim R M
```

## Tag 0BUY, a lemma

[Tag 0BUY](https://stacks.math.columbia.edu/tag/0BUY) in the Stacks Project.

**`Dualizing.ringKrullDim_fiber_le_depth_add_ringKrullDim_quotient_of_flat`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Dualizing/Depth.lean, line 282](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/RingTheory/Dualizing/Depth.lean#L282).

> Let `R → S` be a flat local homomorphism with Noetherian local target. If its closed
> fibre is Cohen--Macaulay, then the depth of `S` along an ideal `I` is at least the difference
> between the dimension of the closed fibre and that of its quotient by `I`.

```lean
theorem ringKrullDim_fiber_le_depth_add_ringKrullDim_quotient_of_flat
    (R : Type u) (S : Type v) [CommRing R] [CommRing S] [Algebra R S]
    [IsNoetherianRing S] [IsLocalRing R] [IsLocalRing S]
    [Module.Flat R S] [IsLocalHom (algebraMap R S)] (I : Ideal S)
    (hCM : Module.IsCohenMacaulayAtMaximalIdeal S
      (S ⧸ Ideal.map (algebraMap R S) (maximalIdeal R))) :
    I = ⊤ ∨
      ringKrullDim (S ⧸ Ideal.map (algebraMap R S) (maximalIdeal R)) ≤
        (Module.depth S I S : WithBot ℕ∞) +
        ringKrullDim
            (S ⧸ (Ideal.map (algebraMap R S) (maximalIdeal R) ⊔ I))
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 47.11, Tag 0AVY](https://stacks.math.columbia.edu/tag/0AVY)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
