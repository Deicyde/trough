---
declaration: section
origin: cited
lean: AdequateFunctor.exists_adequate_homEquiv, AdequateFunctor.moduleValuedFunctor_enoughInjectives, AdequateFunctor.fullyFaithful_adequateInclusion, AdequateFunctor.preservesFiniteLimits_adequateInclusion, AdequateFunctor.preservesFiniteColimits_adequateInclusion, AdequateFunctor.adequateCoreflectionAdjunction, AdequateFunctor.preservesFiniteLimits_adequateCoreflection, AdequateFunctor.preservesInjectiveObjects_adequateCoreflection
statement: formalized
proof: formalized
---

# 46.4 Higher exts of adequate functors

Section 46.4 of the Stacks Project, [Tag 06Z5](https://stacks.math.columbia.edu/tag/06Z5). 5 tags here are carried by 21 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 06Z6, a lemma

[Tag 06Z6](https://stacks.math.columbia.edu/tag/06Z6) in the Stacks Project.

**`AdequateFunctor.exists_adequate_homEquiv`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 265](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L265).

> **Stacks Project, Tag 06Z6.** For every module-valued functor `F` there is an adequate
> functor `Q F` and a morphism `Q F ⟶ F` of module-valued functors such that every morphism to `F`
> from an adequate functor factors uniquely through it.

```lean
public lemma exists_adequate_homEquiv
    (F : PresheafOfModules.{max (u + 1) (v + 1) w} (algebraRingDiagram.{v} A)) :
    ∃ (QF : PresheafOfModules.{max (u + 1) (v + 1) w} (algebraRingDiagram.{v} A))
      (_ : IsAdequate (𝟭 _) QF) (q : QF ⟶ F),
      ∀ (G : PresheafOfModules.{max (u + 1) (v + 1) w}
          (algebraRingDiagram.{v} A)), IsAdequate (𝟭 _) G →
        ∀ φ : G ⟶ F, ∃! ψ : G ⟶ QF, ψ ≫ q = φ
```

## Tag 06Z7, a lemma

[Tag 06Z7](https://stacks.math.columbia.edu/tag/06Z7) in the Stacks Project.

**`AdequateFunctor.moduleValuedFunctor_enoughInjectives`**, an instance in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/Basic.lean, line 49](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/Basic.lean#L49). The attribute's comment: “module\_valued\_functors\_enough\_injectives”.

> **Stacks Project, Tag 06Z7.** Module-valued functors on any category of algebras, in
> particular the algebras admitted by a big site, have enough injectives.

```lean
instance moduleValuedFunctor_enoughInjectives (C : Type u) [Category.{v} C]
    (R : Cᵒᵖ ⥤ RingCat.{w}) :
    EnoughInjectives (PresheafOfModules.{max u v w t} R)
```

**`AdequateFunctor.fullyFaithful_adequateInclusion`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 93](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L93). The attribute's comment: “part (1), i is fully faithful”.

> **Stacks Project, Tag 06Z7**, part (1), the full faithfulness of `i`. The adequate functors
> form a full subcategory of the module-valued functors, so their inclusion is fully faithful.

```lean
public noncomputable def fullyFaithful_adequateInclusion :
    (adequate.{u, v, max u v w} A).ι.FullyFaithful
```

**`AdequateFunctor.preservesFiniteLimits_adequateInclusion`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 101](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L101). The attribute's comment: “part (1), i is left exact”.

> **Stacks Project, Tag 06Z7**, part (1), the left exactness of `i`. The adequate functors are
> closed under kernels, so a kernel of adequate functors is already the kernel of the underlying
> module-valued functors.

```lean
public lemma preservesFiniteLimits_adequateInclusion :
    PreservesFiniteLimits (adequate.{u, v, max u v w} A).ι
```

**`AdequateFunctor.preservesFiniteColimits_adequateInclusion`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 111](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L111). The attribute's comment: “part (1), i is right exact”.

> **Stacks Project, Tag 06Z7**, part (1), the right exactness of `i`. The adequate functors are
> closed under cokernels, so a cokernel of adequate functors is already the cokernel of the
> underlying module-valued functors.

```lean
public lemma preservesFiniteColimits_adequateInclusion :
    PreservesFiniteColimits (adequate.{u, v, max u v w} A).ι
```

**`AdequateFunctor.adequateCoreflectionAdjunction`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 256](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L256). The attribute's comment: “part (3), Q is a right adjoint to i”.

> **Stacks Project, Tag 06Z7**, part (3), the adjunction itself: the functor `Q` of
> [Stacks, Tag 06Z6] is a right adjoint to the inclusion `i` of the adequate module-valued
> functors into all module-valued functors.

```lean
public noncomputable def adequateCoreflectionAdjunction :
    (adequate.{u, v, max (u + 1) (v + 1) w} A).ι ⊣ adequateCoreflection.{u, v, w} A
```

**`AdequateFunctor.preservesFiniteLimits_adequateCoreflection`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 294](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L294). The attribute's comment: “part (3), Q is left exact”.

> **Stacks Project, Tag 06Z7**, part (3), the left exactness: a right adjoint preserves all
> limits, in particular the finite ones.

```lean
public lemma preservesFiniteLimits_adequateCoreflection :
    PreservesFiniteLimits (adequateCoreflection.{u, v, w} A)
```

**`AdequateFunctor.preservesInjectiveObjects_adequateCoreflection`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean, line 303](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/Coreflection.lean#L303). The attribute's comment: “part (4)”.

> **Stacks Project, Tag 06Z7**, part (4). The functor `Q` transforms injectives into
> injectives: it is right adjoint to the exact functor `i`, so [Stacks, Tag 015Z] applies.

```lean
public lemma preservesInjectiveObjects_adequateCoreflection :
    (adequateCoreflection.{u, v, w} A).PreservesInjectiveObjects
```

**`AdequateFunctor.adequateFunctor_enoughInjectives`**, an instance in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/EnoughInjectives.lean, line 91](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/EnoughInjectives.lean#L91). The attribute's comment: “adequate\_functors\_enough\_injectives”.

> **Stacks Project, Tag 06Z7.** The adequate module-valued functors on the commutative
> `A`-algebras have enough injectives: every one of them embeds into the extension of a pure
> injective `A`-module, and such an extension is an injective object.

```lean
public instance adequateFunctor_enoughInjectives {A : Type u} [CommRing A] :
    EnoughInjectives ((adequate.{u, v, max u v w} A).FullSubcategory)
```

**`AdequateFunctor.adequate_isWeakSerreClass`**, an instance in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/WeakSerre.lean, line 79](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/WeakSerre.lean#L79). The attribute's comment: “part (1), the image of i is a weak Serre subcategory”.

> **Stacks Project, Tag 06Z7**, part (1), the image of `i` is a weak Serre subcategory. The
> adequate module-valued functors are a strictly full subcategory containing the zero functor and
> closed under kernels, cokernels and extensions, which is the characterisation of a weak Serre
> subcategory of [Stacks, Tag 0754].

```lean
public instance adequate_isWeakSerreClass :
    (adequate.{u, u, u} A).IsWeakSerreClass
```

**`AdequateFunctor.adequateInclusion_fullyFaithful_exact_isWeakSerreClass`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/WeakSerre.lean, line 95](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsBase/WeakSerre.lean#L95). The attribute's comment: “part (1)”.

> **Stacks Project, Tag 06Z7**, part (1), in full and at one instantiation: the inclusion `i`
> of the adequate module-valued functors into all module-valued functors on `Alg_A` is fully
> faithful and exact, and its image is a weak Serre subcategory.
>
> The three conjuncts other than the last are instantiations of
> `AdequateFunctor.fullyFaithful_adequateInclusion`,
> `AdequateFunctor.preservesFiniteLimits_adequateInclusion` and
> `AdequateFunctor.preservesFiniteColimits_adequateInclusion`, which hold at the wider
> `adequate.{u, v, max u v w}`; the last holds at the universes of
> `AdequateFunctor.isAdequate_of_shortExact`. This conjunction records that all four are
> simultaneously available for one and the same category, namely the module-valued functors on the
> `A`-algebras whose carriers lie in the universe of `A`.

```lean
public theorem adequateInclusion_fullyFaithful_exact_isWeakSerreClass :
    (adequate.{u, u, u} A).ι.Full ∧ (adequate.{u, u, u} A).ι.Faithful ∧
      PreservesFiniteLimits (adequate.{u, u, u} A).ι ∧
      PreservesFiniteColimits (adequate.{u, u, u} A).ι ∧
      (adequate.{u, u, u} A).IsWeakSerreClass
```

## Tag 06ZH, a lemma

[Tag 06ZH](https://stacks.math.columbia.edu/tag/06ZH) in the Stacks Project.

**`AdequateFunctor.subsingleton_zExt_isLinearlyAdequate_moduleExtension`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtAll.lean, line 178](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtAll.lean#L178). The attribute's comment: “every degree i > 0, by the source's two dimension shifts from Tag 06ZG”.

> **Stacks Project, Tag 06ZH.** Let `A` be a ring, `M` an `A`-module and `L` a linearly adequate
> module-valued functor on the commutative `A`-algebras. Then `Ext^i(L, M̲) = 0` for every `i > 0`,
> where `M̲` is `B ↦ B ⊗[A] M`.

```lean
theorem subsingleton_zExt_isLinearlyAdequate_moduleExtension
    (L : PresheafOfModules.{max (u + 1) (v + 1) w} (algebraRingDiagram.{v} A))
    (hL : IsLinearlyAdequate (𝟭 _) L)
    (M : ModuleCat.{max (u + 1) (v + 1) w} A) (i : ℤ) (hi : 0 < i) :
    Subsingleton (Abelian.zExt L (moduleExtension.{max (u + 1) (v + 1) w, v} A M) i)
```

**`AdequateFunctor.subsingleton_zExt_of_isLinearlyAdequate`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/LinearlyAdequate.lean, line 183](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/LinearlyAdequate.lean#L183). The attribute's comment: “The positive-degree vanishing for the functor of a finitely presented module, Tag 06ZG, is a hypothesis. Only its degree-two case is proved in this library, in `AdequateFunctor.subsingleton_zExt_moduleExtension_two`, while this proof needs degrees at least three: both short exact sequences used here are flanked by projective objects, so the degree shift along them is an isomorphism and those degrees of Tag 06ZG carry the content of this tag itself. The source derives Tag 06ZG from Tag 06ZA, which is false as stated and is refuted by `AdequateFunctor.not_forall_hasRightExactTangentFunctor_of_injective`.”.

> Let `A` be a commutative ring, `M` an `A`-module and `L` a linearly adequate module-valued
> functor on the commutative `A`-algebras. Then `Ext^i(L, M̲)` vanishes for `i > 0`, where `M̲`
> is the module-valued functor `B ↦ B ⊗[A] M`.

```lean
public theorem subsingleton_zExt_of_isLinearlyAdequate {A : Type u} [CommRing A]
    (L : PresheafOfModules.{max u v w} (algebraRingDiagram.{v} A)) (hL : IsLinearlyAdequate (𝟭 _) L)
    (M : ModuleCat.{max u v w} A)
    (hM : ∀ P : ModuleCat.{max u v w} A, Module.FinitePresentation A P → ∀ j : ℤ, 0 < j →
      Subsingleton (Abelian.zExt (moduleExtension.{max u v w, v} A P)
        (moduleExtension.{max u v w, v} A M) j))
    (i : ℤ) (hi : 0 < i) :
    Subsingleton (Abelian.zExt L (moduleExtension.{max u v w, v} A M) i)
```

## Tag 06ZG, a lemma

[Tag 06ZG](https://stacks.math.columbia.edu/tag/06ZG) in the Stacks Project.

**`AdequateFunctor.subsingleton_zExt_moduleExtension_of_finitePresentation`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtAll.lean, line 153](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtAll.lean#L153). The attribute's comment: “every degree i > 0; the published proof via Tag 06ZA is replaced by the transfer along phi\_N^* -| psi\_N^* and a dual-number scaling argument”.

> **Stacks Project, Tag 06ZG.** For `A`-modules `M` and `P` with `P` of finite presentation,
> `Ext^i(P̲, M̲) = 0` for every `i > 0` in the category of module-valued functors on the commutative
> `A`-algebras, where `X̲` is `B ↦ B ⊗[A] X`.

```lean
theorem subsingleton_zExt_moduleExtension_of_finitePresentation
    (M P : ModuleCat.{max (u + 1) (v + 1) w} A) [Module.FinitePresentation A P]
    (i : ℤ) (hi : 0 < i) :
    Subsingleton (Abelian.zExt (moduleExtension.{max (u + 1) (v + 1) w, v} A P)
      (moduleExtension.{max (u + 1) (v + 1) w, v} A M) i)
```

**`AdequateFunctor.subsingleton_zExt_moduleExtension_three`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtHigher.lean, line 131](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtHigher.lean#L131). The attribute's comment: “degree 3, by a double dimension shift to Ext¹ out of a linearly adequate functor, which vanishes by Tag 06V7”.

> **Stacks Project, Tag 06ZG in degree three.** For an `A`-module `P` of finite
> presentation, `Ext³` from the module-valued functor `B ↦ B ⊗[A] P` to `B ↦ B ⊗[A] M` vanishes
> in the category of module-valued functors on the commutative `A`-algebras.

```lean
theorem subsingleton_zExt_moduleExtension_three [Module.FinitePresentation A P] :
    Subsingleton (Abelian.zExt (moduleExtension.{max u v w, v} A P)
      (moduleExtension.{max u v w, v} A M) 3)
```

**`AdequateFunctor.subsingleton_zExt_moduleExtension_one`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtTwo.lean, line 818](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtTwo.lean#L818). The attribute's comment: “degree 1, via the universal section over the square-zero extension by the cokernel of the transpose of a presentation”.

> **Stacks Project, Tag 06ZG in degree one.**  For an `A`-module `P` of finite
> presentation, `Ext¹` from the module-valued functor `B ↦ B ⊗[A] P` to `B ↦ B ⊗[A] M` vanishes
> in the category of module-valued functors on the commutative `A`-algebras.

```lean
theorem subsingleton_zExt_moduleExtension_one [Module.FinitePresentation A P] :
    Subsingleton (Abelian.zExt (moduleExtension.{max u v w, v} A P)
      (moduleExtension.{max u v w, v} A M) 1)
```

**`AdequateFunctor.subsingleton_zExt_moduleExtension_two_large`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtTwo.lean, line 830](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtTwo.lean#L830). The attribute's comment: “degree 2, via Tag 06V0 and projectivity of the free module functors”.

> **Stacks Project, Tag 06ZG in degree two.**  For an `A`-module `P` of finite presentation,
> `Ext²` from the module-valued functor `B ↦ B ⊗[A] P` to `B ↦ B ⊗[A] M` vanishes in the
> category of module-valued functors on the commutative `A`-algebras.

```lean
theorem subsingleton_zExt_moduleExtension_two_large [Module.FinitePresentation A P] :
    Subsingleton (Abelian.zExt (moduleExtension.{max u v w, v} A P)
      (moduleExtension.{max u v w, v} A M) 2)
```

**`AdequateFunctor.subsingleton_zExt_moduleExtension_two`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtTwo.lean, line 861](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtTwo.lean#L861). The attribute's comment: “degree 2, via Tag 06V0 and projectivity of the free module functors”.

> **Stacks Project, Tag 06ZG in degree two.**  For an `A`-module `P` of finite presentation,
> `Ext²` from the module-valued functor `B ↦ B ⊗[A] P` to `B ↦ B ⊗[A] M` vanishes in the
> category of module-valued functors on the commutative `A`-algebras.

```lean
theorem subsingleton_zExt_moduleExtension_two [Module.FinitePresentation A P] :
    Subsingleton (Abelian.zExt (moduleExtension.{max u v, v} A P)
      (moduleExtension.{max u v, v} A M) 2)
```

## Tag 06ZI, a lemma

[Tag 06ZI](https://stacks.math.columbia.edu/tag/06ZI) in the Stacks Project.

**`AdequateFunctor.isZero_rightDerivedPlus_adequateCoreflection_of_isAdequate`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtAll.lean, line 190](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/FinitelyPresentedExtAll.lean#L190). The attribute's comment: “every degree p > 0 and every adequate F”.

> **Stacks Project, Tag 06ZI.** The higher right derived functors of the coreflection `Q` onto
> the adequate module-valued functors vanish: `R^p Q(F) = 0` for every `p > 0` and every adequate
> functor `F`.

```lean
theorem isZero_rightDerivedPlus_adequateCoreflection_of_isAdequate
    (F : PresheafOfModules.{max (u + 1) (v + 1) w} (algebraRingDiagram.{v} A))
    (hF : IsAdequate (𝟭 _) F)
    (p : ℤ) (hp : 0 < p) :
    IsZero (((adequateCoreflection.{u, v, w} A).rightDerivedPlus p).obj F)
```

**`AdequateFunctor.isZero_rightDerivedPlus_one_adequateCoreflection`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/Vanishing.lean, line 278](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/Vanishing.lean#L278). The attribute's comment: “degree 1, from Tag 06V7 and the covering of Tag 06UX”.

> **Stacks Project, Tag 06ZI in degree one.** The first right derived functor of the
> coreflection `Q` onto the adequate module-valued functors vanishes on every adequate functor `F`.
> On an injective resolution `F → I ⁎`, a degree-one cycle of `Q(I ⁎)` restricted along a linearly
> adequate functor `L` is a boundary, because `Ext¹(L, F)` vanishes by Tag 06V7; the linearly
> adequate functors cover every adequate functor by Tag 06UX.

```lean
public theorem isZero_rightDerivedPlus_one_adequateCoreflection
    (F : PresheafOfModules.{max (u + 1) (v + 1) w} (algebraRingDiagram.{v} A))
    (hF : IsAdequate (𝟭 _) F) :
    IsZero (((adequateCoreflection.{u, v, w} A).rightDerivedPlus 1).obj F)
```

**`AdequateFunctor.isZero_rightDerivedPlus_adequateCoreflection`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/Vanishing.lean, line 341](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Adequate/HigherExtsAdequate/Vanishing.lean#L341). The attribute's comment: “the positive-degree vanishing of the extension groups between extensions of modules, one finitely presented, is a hypothesis: that is Tag 06ZG, which is absent from this library.”.

> **Stacks Project, Tag 06ZI.** The higher right derived functors of the coreflection `Q` onto
> the adequate module-valued functors vanish in positive degrees on every adequate functor.

```lean
public theorem isZero_rightDerivedPlus_adequateCoreflection
    (hFP : ∀ M P : ModuleCat.{max (u + 1) (v + 1) w} A, Module.FinitePresentation A P →
      ∀ j : ℤ, 0 < j → Subsingleton (Abelian.zExt
        (moduleExtension.{max (u + 1) (v + 1) w, v} A P)
        (moduleExtension.{max (u + 1) (v + 1) w, v} A M) j))
    (F : PresheafOfModules.{max (u + 1) (v + 1) w} (algebraRingDiagram.{v} A))
    (hF : IsAdequate (𝟭 _) F)
    (p : ℤ) (hp : 0 < p) :
    IsZero (((adequateCoreflection.{u, v, w} A).rightDerivedPlus p).obj F)
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 46.4, Tag 06Z5](https://stacks.math.columbia.edu/tag/06Z5)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
