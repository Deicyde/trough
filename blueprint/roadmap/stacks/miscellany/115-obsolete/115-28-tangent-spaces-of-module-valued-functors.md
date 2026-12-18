---
declaration: section
origin: cited
lean: AdequateFunctor.tangentKernel, AdequateFunctor.tangentFunctor, AdequateFunctor.tangentDecompositionData, AdequateFunctor.tangentMultiplicationData, AdequateFunctor.tangentDecomposition_fst, AdequateFunctor.tangentDecomposition_naturality, AdequateFunctor.tangentMultiplication_naturality, AdequateFunctor.tangentModule_subsingleton
statement: formalized
proof: formalized
---

# 115.28 Tangent spaces of module-valued functors

Section 115.28 of the Stacks Project, [Tag 0HC9](https://stacks.math.columbia.edu/tag/0HC9). 6 tags here are carried by 23 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e).

## Tag 06Z8, a lemma

[Tag 06Z8](https://stacks.math.columbia.edu/tag/06Z8) in the Stacks Project.

**`AdequateFunctor.tangentKernel`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 213](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L213). The attribute's comment: “parts (1) and (2): the kernel with its restricted module structure”.

> The tangent kernel, with scalars restricted along the zero section `B → B[N]`.

```lean
noncomputable def tangentKernel (X : AlgebraModulePair.{v} A) :
    Submodule X.algebra (extensionValue A F X)
```

**`AdequateFunctor.tangentFunctor`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 269](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L269). The attribute's comment: “part (3): the canonical tangent functor”.

> The canonical tangent functor on pairs of algebras and modules.

```lean
noncomputable def tangentFunctor : TangentFunctorData A F
```

**`AdequateFunctor.tangentDecompositionData`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 327](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L327). The attribute's comment: “the canonical direct-sum decomposition”.

> The canonical decomposition, specified by the sum of the zero section and the kernel
> inclusion as its inverse.

```lean
noncomputable def tangentDecompositionData (X : AlgebraModulePair.{v} A) :
    TangentDecompositionData A F X
```

**`AdequateFunctor.tangentMultiplicationData`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 404](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L404). The attribute's comment: “part (4): the canonical multiplication map”.

> Multiplication by the square-zero ideal, specified on pure tensors.

```lean
noncomputable def tangentMultiplicationData (X : AlgebraModulePair.{v} A) :
    {μ : TensorProduct X.algebra X.module (moduleValue A F X.algebra) →ₗ[X.algebra]
        tangentModule A F X //
      ∀ (n : X.module) (y : moduleValue A F X.algebra),
        (μ (TensorProduct.tmul X.algebra n y) : extensionValue A F X) =
          squareZeroInr A X n •
            moduleValueMap A F (squareZeroSection A X) y}
```

**`AdequateFunctor.tangentDecomposition_fst`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 478](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L478). The attribute's comment: “the augmentation coordinate of the decomposition”.

> The first coordinate of the canonical decomposition is the augmentation.

```lean
lemma tangentDecomposition_fst (X : AlgebraModulePair.{v} A) (x : extensionValue A F X) :
    (tangentDecomposition A F X x).1 =
      moduleValueMap A F (squareZeroAugmentation A X) x
```

**`AdequateFunctor.tangentDecomposition_naturality`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 493](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L493). The attribute's comment: “naturality of the decomposition”.

> The decomposition is natural for morphisms of pairs, including changes of base algebra.

```lean
lemma tangentDecomposition_naturality {X Y : AlgebraModulePair.{v} A} (f : X ⟶ Y)
    (x : extensionValue A F X) :
    tangentDecomposition A F Y (moduleValueMap A F (squareZeroMap A f) x) =
      (moduleValueMap A F f.base (tangentDecomposition A F X x).1,
        (tangentFunctor A F).map f (tangentDecomposition A F X x).2)
```

**`AdequateFunctor.tangentMultiplication_naturality`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 520](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L520). The attribute's comment: “part (4): naturality of multiplication”.

> The multiplication maps form a natural transformation on the category of pairs.

```lean
lemma tangentMultiplication_naturality {X Y : AlgebraModulePair.{v} A} (f : X ⟶ Y)
    (t : TensorProduct X.algebra X.module (moduleValue A F X.algebra)) :
    (tangentFunctor A F).map f (tangentMultiplication A F X t) =
      tangentMultiplication A F Y
        (TensorProduct.map f.linear (moduleValueMap A F f.base) t)
```

**`AdequateFunctor.tangentModule_subsingleton`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 546](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L546). The attribute's comment: “part (5): vanishing at the zero module”.

> The tangent module of a zero module is zero.

```lean
lemma tangentModule_subsingleton (X : AlgebraModulePair.{v} A) [Subsingleton X.module] :
    Subsingleton (tangentModule A F X)
```

**`AdequateFunctor.tangentFunctor_map_eq_zero`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 581](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L581). The attribute's comment: “part (5): zero module maps induce zero tangent maps”.

> A morphism of pairs whose module map is zero induces the zero tangent map.

```lean
lemma tangentFunctor_map_eq_zero {X Y : AlgebraModulePair.{v} A} (f : X ⟶ Y)
    (hf : f.linear = 0) : (tangentFunctor A F).map f = 0
```

## Tag 06ZA, an example

[Tag 06ZA](https://stacks.math.columbia.edu/tag/06ZA) in the Stacks Project.

**`AdequateFunctor.map_comp_eq_zero_and_epi_tangentFunctorAt_map_of_injective`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/InjectiveTangentSurjective.lean, line 236](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/InjectiveTangentSurjective.lean#L236). The attribute's comment: “Stacks erratum, corrected statement: the tangent sequence `TI(B,N₁) → TI(B,N) → TI(B,N₂) → 0` of an injective module-valued functor is a complex and is exact at `TI(B,N₂)`. Exactness at `TI(B,N)`, also asserted by the source, is false: its negation is `AdequateFunctor.not_forall_exact_map_tangentFunctorAt_of_injective`. The module universe of `I` is the universe of the algebras.”.

> **Tag 06ZA, corrected.  Stacks erratum.**  Let `I` be an injective object of the category
> of module-valued functors on `Alg_A`.  For every `A`-algebra `B` and every short exact
> sequence `0 → N₁ → N → N₂ → 0` of `B`-modules, the sequence
> `TI(B, N₁) → TI(B, N) → TI(B, N₂) → 0` is a complex and is exact at `TI(B, N₂)`: the
> composite `TI(B, N₁) → TI(B, N₂)` is zero and `TI(B, N) → TI(B, N₂)` is an epimorphism.
>
> The source asserts that the sequence is exact.  **Exactness at `TI(B, N)` is false**, and is
> refuted by `AdequateFunctor.not_forall_exact_map_tangentFunctorAt_of_injective`: the
> counterexample takes the field `k = ℚ`, the algebra `C = k[ε]/(ε²)`, the injective `C`-module
> `J = Hom_k(C, k)` and the coinduced functor `I(D) = ∏_{α : D →ₐ C} J`, whose tangent module
> `TI(k, V)` is the functions `V^* → J` vanishing at `0`; on `0 → k → k² → k → 0` the function
> sending the first-coordinate functional to `0 ≠ j ∈ J` and everything else to `0` is killed
> by `TI(k, k²) → TI(k, k)` and is not in the image of `TI(k, k) → TI(k, k²)`, every element of
> which takes equal values at `(1, 0)` and `(1, 1)`.
>
> Surjectivity at `TI(B, N₂)` is unaffected: its proof does not use the coequalizer step that
> the counterexample refutes.

```lean
theorem map_comp_eq_zero_and_epi_tangentFunctorAt_map_of_injective
    (I : PresheafOfModules.{v} (algebraStructurePresheaf.{v} A)) [Injective I]
    (B : Type v) [CommRing B] [Algebra A B] (S : ShortComplex (ModuleCat.{v} B))
    (hS : S.ShortExact) :
    (tangentFunctorAt A I B).map S.f ≫ (tangentFunctorAt A I B).map S.g = 0 ∧
      Epi ((tangentFunctorAt A I B).map S.g)
```

**`AdequateFunctor.not_forall_exact_map_tangentFunctorAt_of_injective`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Examples/Algebra/InjectiveTangentNotRightExact.lean, line 441](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Examples/Algebra/InjectiveTangentNotRightExact.lean#L441). The attribute's comment: “Stacks erratum: the negation of the exactness at `TI(B,N)` asserted by the source, witnessed by the injective functor coinduced from `ℚ[ε]` and the sequence `0 → ℚ → ℚ² → ℚ → 0`. The corrected statement is `AdequateFunctor.map_comp_eq_zero_and_epi_tangentFunctorAt_map_of_injective`.”.

> **Exactness at `TI(B, N)` in Tag 06ZA is false.  Stacks erratum.**
> The source asserts that for every ring `A`, every injective object `I` of the category of
> module-valued functors on `Alg_A`, every `A`-algebra `B` and every short exact sequence
> `0 → N₁ → N → N₂ → 0` of `B`-modules, the sequence `TI(B, N₁) → TI(B, N) → TI(B, N₂) → 0` is
> exact.  This is the negation of its exactness at the middle term `TI(B, N)`.
>
> The witness is the one of
> `AdequateFunctor.not_forall_hasRightExactTangentFunctor_of_injective`: the injective functor
> `AdequateFunctor.coinducedDualNum` and `0 → ℚ → ℚ² → ℚ → 0`.  Since the other conjunct,
> exactness at `TI(B, N₂)`, does hold for every injective functor
> (`AdequateFunctor.epi_tangentFunctorAt_map_of_injective`), middle exactness is exactly the
> part that fails.  The corrected statement is
> `AdequateFunctor.map_comp_eq_zero_and_epi_tangentFunctorAt_map_of_injective`.

```lean
theorem not_forall_exact_map_tangentFunctorAt_of_injective :
    ¬ ∀ (A : Type) [CommRing A]
        (I : PresheafOfModules.{0} (algebraStructurePresheaf.{0} A)), Injective I →
        ∀ (B : Type) [CommRing B] [Algebra A B] (S : ShortComplex (ModuleCat.{0} B)),
          S.ShortExact → (S.map (tangentFunctorAt A I B)).Exact
```

## Tag 06ZB, a lemma

[Tag 06ZB](https://stacks.math.columbia.edu/tag/06ZB) in the Stacks Project.

**`AdequateFunctor.tangentTensorEquiv`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/FinitelyPresentedTangent.lean, line 761](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/FinitelyPresentedTangent.lean#L761). The attribute's comment: “tensor\_finitely\_presented”.

> The canonical tensor-product description of the tangent module of a
> finitely presented module, using the second action on both tangent modules.

```lean
noncomputable def tangentTensorEquiv
    (S : RightExactTangentFunctor.{u, v, w})
    (B : Type v) [CommRing B] [Algebra S.A B]
    (N : Type v) [AddCommGroup N] [Module B N]
    [Module.FinitePresentation B N] :
    let X : AlgebraModulePair.{v} S.A := { algebra := B, module := B }
    let Y : AlgebraModulePair.{v} S.A := { algebra := B, module := N }
    letI : Module B (tangentModule S.A S.F X) :=
      (secondModuleStructure S X).val
    letI : Module B (tangentModule S.A S.F Y) :=
      (secondModuleStructure S Y).val
    { e : TensorProduct B (tangentModule S.A S.F X) N ≃ₗ[B]
        tangentModule S.A S.F Y //
      ∀ (x : tangentModule S.A S.F X) (n : N),
        e (TensorProduct.tmul B x n) =
          (tangentFunctor S.A S.F).map
            ({ base := AlgHom.id S.A B
               linear := (LinearMap.id : B →ₗ[B] B).smulRight n } : X ⟶ Y) x }
```

**`AdequateFunctor.tangentModule_prod_bijective`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean, line 62](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean#L62). The attribute's comment: “direct\_sum”.

> A right exact tangent functor carries a binary direct sum of modules to
> the direct sum of their tangent modules, via the two projections.

```lean
theorem tangentModule_prod_bijective
    (T : RightExactTangentFunctor.{u, v, w})
    (B : Type v) [CommRing B] [Algebra T.A B]
    (N₁ N₂ : Type v) [AddCommGroup N₁] [Module B N₁]
    [AddCommGroup N₂] [Module B N₂] :
    Function.Bijective
      (fun x : tangentModule T.A T.F
          ({ algebra := B, module := N₁ × N₂ } : AlgebraModulePair.{v} T.A) =>
        ((tangentFunctor T.A T.F).map
            ({ base := AlgHom.id T.A B
               linear := LinearMap.fst B N₁ N₂ } :
              ({ algebra := B, module := N₁ × N₂ } : AlgebraModulePair.{v} T.A) ⟶
              ({ algebra := B, module := N₁ } : AlgebraModulePair.{v} T.A)) x,
         (tangentFunctor T.A T.F).map
            ({ base := AlgHom.id T.A B
               linear := LinearMap.snd B N₁ N₂ } :
              ({ algebra := B, module := N₁ × N₂ } : AlgebraModulePair.{v} T.A) ⟶
              ({ algebra := B, module := N₂ } : AlgebraModulePair.{v} T.A)) x))
```

**`AdequateFunctor.secondModuleStructure`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean, line 299](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean#L299). The attribute's comment: “second\_module\_structure”.

> The second module structure on a tangent module, characterized by the
> action induced by multiplication on the module variable.

```lean
noncomputable def secondModuleStructure (X : AlgebraModulePair.{v} S.A) :
    { m : Module X.algebra (tangentModule S.A S.F X) //
      ∀ (b : X.algebra) (x : tangentModule S.A S.F X),
        m.toDistribMulAction.toSMul.smul b x =
          secondScalarAction S.A S.F X x b }
```

**`AdequateFunctor.secondScalarAction_naturality`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean, line 403](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean#L403). The attribute's comment: “second\_module\_structure”.

> Tangent maps commute with the second scalar action, semilinearly over
> their maps of base algebras.

```lean
theorem secondScalarAction_naturality {X Y : AlgebraModulePair.{v} S.A}
    (f : X ⟶ Y) (x : tangentModule S.A S.F X) (b : X.algebra) :
    (tangentFunctor S.A S.F).map f (secondScalarAction S.A S.F X x b) =
      secondScalarAction S.A S.F Y ((tangentFunctor S.A S.F).map f x) (f.base b)
```

**`AdequateFunctor.tangentMultiplication_smul_second`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean, line 455](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean#L455). The attribute's comment: “multiplication\_map\_linear”.

> The canonical tangent multiplication map is linear for the second
> `B`-module structure on the tangent module.

```lean
theorem tangentMultiplication_smul_second (S : RightExactTangentFunctor.{u, v, w})
    (X : AlgebraModulePair.{v} S.A) (b : X.algebra)
    (t : TensorProduct X.algebra X.module (moduleValue S.A S.F X.algebra)) :
    (secondModuleStructure S X).val.toDistribMulAction.toSMul.smul b
        (tangentMultiplication S.A S.F X t) =
      tangentMultiplication S.A S.F X (b • t)
```

**`AdequateFunctor.secondScalarAction`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 616](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L616). The attribute's comment: “second\_scalar\_action”.

> The second scalar operation on a tangent module, induced by multiplication
> on the module variable.

```lean
noncomputable def secondScalarAction (X : AlgebraModulePair.{v} A)
    (x : tangentModule A F X) (b : X.algebra) : tangentModule A F X
```

## Tag 06ZC, an item

[Tag 06ZC](https://stacks.math.columbia.edu/tag/06ZC) in the Stacks Project.

**`AdequateFunctor.tangentMultiplication_smul_second`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean, line 455](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/SecondModuleStructure.lean#L455).

> The canonical tangent multiplication map is linear for the second
> `B`-module structure on the tangent module.

```lean
theorem tangentMultiplication_smul_second (S : RightExactTangentFunctor.{u, v, w})
    (X : AlgebraModulePair.{v} S.A) (b : X.algebra)
    (t : TensorProduct X.algebra X.module (moduleValue S.A S.F X.algebra)) :
    (secondModuleStructure S X).val.toDistribMulAction.toSMul.smul b
        (tangentMultiplication S.A S.F X t) =
      tangentMultiplication S.A S.F X (b • t)
```

## Tag 06ZD, an item

[Tag 06ZD](https://stacks.math.columbia.edu/tag/06ZD) in the Stacks Project.

**`AdequateFunctor.tangentTensorEquiv`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/FinitelyPresentedTangent.lean, line 761](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/FinitelyPresentedTangent.lean#L761).

> The canonical tensor-product description of the tangent module of a
> finitely presented module, using the second action on both tangent modules.

```lean
noncomputable def tangentTensorEquiv
    (S : RightExactTangentFunctor.{u, v, w})
    (B : Type v) [CommRing B] [Algebra S.A B]
    (N : Type v) [AddCommGroup N] [Module B N]
    [Module.FinitePresentation B N] :
    let X : AlgebraModulePair.{v} S.A := { algebra := B, module := B }
    let Y : AlgebraModulePair.{v} S.A := { algebra := B, module := N }
    letI : Module B (tangentModule S.A S.F X) :=
      (secondModuleStructure S X).val
    letI : Module B (tangentModule S.A S.F Y) :=
      (secondModuleStructure S Y).val
    { e : TensorProduct B (tangentModule S.A S.F X) N ≃ₗ[B]
        tangentModule S.A S.F Y //
      ∀ (x : tangentModule S.A S.F X) (n : N),
        e (TensorProduct.tmul B x n) =
          (tangentFunctor S.A S.F).map
            ({ base := AlgHom.id S.A B
               linear := (LinearMap.id : B →ₗ[B] B).smulRight n } : X ⟶ Y) x }
```

## Tag 06ZF, a lemma

[Tag 06ZF](https://stacks.math.columbia.edu/tag/06ZF) in the Stacks Project.

**`AdequateFunctor.rightExactTangentFunctor_of_shortExact`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/RightExactPermanence.lean, line 260](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/RightExactPermanence.lean#L260). The attribute's comment: “extension\_permanence”.

> Property `(*)` is stable under extensions of module-valued functors.

```lean
theorem rightExactTangentFunctor_of_shortExact
    (S : ShortComplex (PresheafOfModules.{w} (algebraStructurePresheaf.{v} A)))
    (hS : S.ShortExact)
    (hF : HasRightExactTangentFunctor A S.X₁)
    (hH : HasRightExactTangentFunctor A S.X₃) :
    HasRightExactTangentFunctor A S.X₂
```

**`AdequateFunctor.hasRightExactTangentFunctor_of_shortExact`**, a lemma in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/RightExactPermanence.lean, line 372](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/RightExactPermanence.lean#L372). The attribute's comment: “quotient\_permanence”.

> Property `(*)` passes to the quotient in a short exact sequence of
> module-valued functors.

```lean
public lemma hasRightExactTangentFunctor_of_shortExact
    (A : Type u) [CommRing A]
    (S : ShortComplex (PresheafOfModules.{w} (AdequateFunctor.algebraStructurePresheaf.{v} A)))
    (hS : S.ShortExact)
    (hF : AdequateFunctor.HasRightExactTangentFunctor A S.X₁)
    (hG : AdequateFunctor.HasRightExactTangentFunctor A S.X₂) :
    AdequateFunctor.HasRightExactTangentFunctor A S.X₃
```

**`AdequateFunctor.hasRightExactTangentFunctor_pullback`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/RightExactPermanence.lean, line 508](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/RightExactPermanence.lean#L508). The attribute's comment: “pullback\_permanence”.

> Property `(*)` passes to a pullback of a short exact sequence of
> module-valued functors.

```lean
public theorem hasRightExactTangentFunctor_pullback
    {A : Type u} [CommRing A]
    (S : ShortComplex (PresheafOfModules.{w} (algebraStructurePresheaf.{v} A)))
    (hS : S.ShortExact)
    {H' : PresheafOfModules.{w} (algebraStructurePresheaf.{v} A)}
    (f : H' ⟶ S.X₃)
    (hF : HasRightExactTangentFunctor A S.X₁)
    (hH' : HasRightExactTangentFunctor A H') :
    HasRightExactTangentFunctor A (pullback S.g f)
```

**`AdequateFunctor.HasRightExactTangentFunctor`**, an abbrev in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean, line 680](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/Algebra/Module/Adequate/Tangent/TangentFunctor.lean#L680). The attribute's comment: “property”.

> Property `(*)`: over every `A`-algebra, the tangent functor sends a short exact
> sequence of modules to an exact sequence ending in an epimorphism.

```lean
abbrev HasRightExactTangentFunctor : Prop
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 115.28, Tag 0HC9](https://stacks.math.columbia.edu/tag/0HC9)
- [AxiomMath/Stacks at d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e)
