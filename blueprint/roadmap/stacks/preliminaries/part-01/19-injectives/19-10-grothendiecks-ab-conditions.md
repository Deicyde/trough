---
declaration: section
origin: cited
lean: Stacks.Injectives.IsGenerator, Stacks.Injectives.isGenerator_iff_subobject, Stacks.Injectives.isGenerator_iff_isSeparator, Stacks.Injectives.isGrothendieckAbelian_iff_ab5_and_exists_isGenerator, Stacks.Injectives.hasCoproducts_iff_hasColimitsOfSize, Stacks.Injectives.hasProducts_iff_hasLimitsOfSize, Stacks.Injectives.isGrothendieckAbelian_iff_hasCoproducts_ab5_and_exists_isGenerator, CategoryTheory.Limits.HasCoproducts
statement: formalized
proof: formalized
---

# 19.10 Grothendieck's AB conditions

Section 19.10 of the Stacks Project, [Tag 079A](https://stacks.math.columbia.edu/tag/079A). 1 tag here is carried by 7 declarations of the repository (all in StacksFrontier) and 4 registered declarations, quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 079B, a definition

[Tag 079B](https://stacks.math.columbia.edu/tag/079B) in the Stacks Project.

**`Stacks.Injectives.IsGenerator`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 92](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L92). The attribute's comment: “generator”.

> An object `U` of `C` is a *generator* if for every `N ⊂ M` with `N ≠ M` there is a morphism
> `U ⟶ M` which does not factor through `N`. A subobject `N ⊂ M` is given by a monomorphism
> `i : N ⟶ M`, and `N ≠ M` says that `i` is not an isomorphism.
>
> Mathlib has no name for this condition; it uses `CategoryTheory.IsSeparator` instead, with which
> this agrees by `Stacks.Injectives.isGenerator_iff_isSeparator`.

```lean
def IsGenerator (U : C) : Prop
```

**`Stacks.Injectives.isGenerator_iff_subobject`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 100](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L100). The attribute's comment: “generator as a subobject condition”.

> The definition of a generator, phrased with subobjects: `U` is a generator if and only if for
> every object `M` and every subobject `N` of `M` other than `M` itself there is a morphism `U ⟶ M`
> which does not factor through `N`.

```lean
theorem isGenerator_iff_subobject (U : C) :
    IsGenerator U ↔ ∀ (M : C) (N : Subobject M), N ≠ ⊤ →
      ∃ u : U ⟶ M, ∀ v : U ⟶ (N : C), v ≫ N.arrow ≠ u
```

**`Stacks.Injectives.isGenerator_iff_isSeparator`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 124](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L124). The attribute's comment: “generator is separator”.

> A generator in the sense of the Stacks project is the same thing as a separator in the sense of
> Mathlib: morphisms out of `U` see every proper subobject if and only if they distinguish parallel
> morphisms.
>
> From left to right: if `f : X ⟶ Y` is killed by every morphism `U ⟶ X` then every such morphism
> factors through `ker f`, which therefore cannot be a proper subobject of `X`, so `f = 0`. From
> right to left: if `i : N ⟶ M` is a monomorphism through which every morphism `U ⟶ M` factors, then
> every morphism `U ⟶ M` is killed by `coker i ≠ 0`, so `i` is an epimorphism and hence, `C` being
> balanced, an isomorphism.

```lean
theorem isGenerator_iff_isSeparator (U : C) : IsGenerator U ↔ IsSeparator U
```

**`Stacks.Injectives.isGrothendieckAbelian_iff_ab5_and_exists_isGenerator`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 159](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L159). The attribute's comment: “Grothendieck abelian category”.

> An abelian category is a *Grothendieck abelian category* if it has AB5 and a generator. Both
> sides are expressed with Mathlib's vocabulary: AB5 at size `v` is
> `CategoryTheory.AB5OfSize.{v, v}`, and `CategoryTheory.IsGrothendieckAbelian.{v}` is Mathlib's
> class.
>
> The equivalence is stated at `w = v`, for `v` the hom universe of `C`, because Mathlib's class
> carries the further requirement `LocallySmall.{w} C`, which has no counterpart in the Stacks
> definition and is vacuous exactly for that choice of `w`. The hypothesis that filtered colimits of
> size `v` exist is part of AB5 as the Stacks project states it, AB5 being AB3 together with
> exactness of filtered colimits; in Mathlib it is the instance argument of
> `CategoryTheory.AB5OfSize`, so it has to be assumed on both sides at once.

```lean
theorem isGrothendieckAbelian_iff_ab5_and_exists_isGenerator
    [HasFilteredColimitsOfSize.{v, v} C] :
    CategoryTheory.IsGrothendieckAbelian.{v} C ↔
      (CategoryTheory.AB5OfSize.{v, v} C ∧ ∃ U : C, IsGenerator U)
```

**`Stacks.Injectives.hasCoproducts_iff_hasColimitsOfSize`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 196](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L196). The attribute's comment: “AB3 gives all colimits”.

> AB3 is the existence of all colimits of size `w` ([Stacks, Tag 002P]).

```lean
theorem hasCoproducts_iff_hasColimitsOfSize : HasCoproducts.{w} C ↔ HasColimitsOfSize.{w, w} C
```

**`Stacks.Injectives.hasProducts_iff_hasLimitsOfSize`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 201](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L201). The attribute's comment: “AB3* gives all limits”.

> AB3\* is the existence of all limits of size `w` ([Stacks, Tag 002N]).

```lean
theorem hasProducts_iff_hasLimitsOfSize : HasProducts.{w} C ↔ HasLimitsOfSize.{w, w} C
```

**`Stacks.Injectives.isGrothendieckAbelian_iff_hasCoproducts_ab5_and_exists_isGenerator`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 213](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L213). The attribute's comment: “Grothendieck abelian category, Stacks definition”.

> **Grothendieck abelian category**: `C` has AB5 and a generator, AB5 including AB3. The direct
> sums and filtered colimits of AB5 are indexed by sets in the hom universe `v` of `C`, the size at
> which the Stacks project's (locally small) categories live. This is exactly Mathlib's
> `CategoryTheory.IsGrothendieckAbelian.{v}` (locally small, exact filtered colimits of size `v`, a
> separator), with no further hypothesis: the filtered colimits under which Mathlib states AB5 are
> provided by AB3.

```lean
theorem isGrothendieckAbelian_iff_hasCoproducts_ab5_and_exists_isGenerator :
    CategoryTheory.IsGrothendieckAbelian.{v} C ↔
      ∃ _ : HasCoproducts.{v} C,
        haveI : HasColimitsOfSize.{v, v} C := has_colimits_of_hasCoequalizers_and_coproducts
        CategoryTheory.AB5OfSize.{v, v} C ∧ ∃ U : C, IsGenerator U
```

Declarations registered for the tag:

- [`CategoryTheory.Limits.HasCoproducts`](https://leanprover-community.github.io/mathlib4_docs/find/?pattern=CategoryTheory.Limits.HasCoproducts#doc) registered with `add_to_stacks` in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 189](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L189) (StacksFrontier): “AB3: direct sums exist”. References: EGA 0 (11.3.1); SGA 4 I (2.1.1); SGA 4 II (4.8); SGA 4 IV (1.1.2); SGA 4 Vbis (3.0.0).
- [`CategoryTheory.AB4OfSize`](https://leanprover-community.github.io/mathlib4_docs/find/?pattern=CategoryTheory.AB4OfSize#doc) registered with `add_to_stacks` in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 190](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L190) (StacksFrontier): “AB4: AB3, and direct sums are exact”.
- [`CategoryTheory.AB5OfSize`](https://leanprover-community.github.io/mathlib4_docs/find/?pattern=CategoryTheory.AB5OfSize#doc) registered with `add_to_stacks` in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 191](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L191) (StacksFrontier): “AB5: AB3, and filtered colimits are exact”. References: EGA 0 (11.1.4); SGA 4 I (7.13); SGA 6 II (3.1).
- [`CategoryTheory.Limits.HasProducts`](https://leanprover-community.github.io/mathlib4_docs/find/?pattern=CategoryTheory.Limits.HasProducts#doc) registered with `add_to_stacks` in [StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean, line 192](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/CategoryTheory/Abelian/GrothendieckAxioms/StacksConditions.lean#L192) (StacksFrontier): “AB3*: products exist”. References: EGA 0 (13.1.1); SGA 4 I (2.1.1); SGA 4 I (2.3).

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 19.10, Tag 079A](https://stacks.math.columbia.edu/tag/079A)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
