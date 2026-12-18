---
declaration: section
origin: cited
lean: AlgebraicGeometry.IsVariety, AlgebraicGeometry.gaussianRationals_isVariety, AlgebraicGeometry.gaussianRationals_product_reducible, AlgebraicGeometry.gaussianRationals_product_not_isVariety, AlgebraicGeometry.gaussianRationals_product_iso_coprod, AlgebraicGeometry.isVariety_pullback
statement: formalized
proof: formalized
---

# 33.3 Varieties

Section 33.3 of the Stacks Project, [Tag 020C](https://stacks.math.columbia.edu/tag/020C). 3 tags here are carried by 6 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e).

## Tag 020D, a definition

[Tag 020D](https://stacks.math.columbia.edu/tag/020D) in the Stacks Project.

**`AlgebraicGeometry.IsVariety`**, a class in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Variety/Defs/Basic.lean, line 55](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Variety/Defs/Basic.lean#L55).

> A scheme over a field is a variety when it is integral and its structure morphism is
> separated and of finite type.
>
> Integrality is a field, not a parent, as for Mathlib's `IsAlgClosure`. As a parent it would
> be an instance `IsVariety k f → IsIntegral X` whose field `k` and morphism `f` the goal
> `IsIntegral X` does not determine, so a failing `IsIntegral X` search would try every field.
> Proofs that need integrality take it from the hypothesis, `have := hX.toIsIntegral`.

```lean
class IsVariety (k : Type u) [Field k] {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) : Prop
    extends IsSeparated f, LocallyOfFiniteType f, QuasiCompact f
```

## Tag 020G, an example

[Tag 020G](https://stacks.math.columbia.edu/tag/020G) in the Stacks Project.

**`AlgebraicGeometry.gaussianRationals_isVariety`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean, line 298](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean#L298). The attribute's comment: “each factor is a variety”.

> `Spec ℚ(i)` is a variety over `ℚ`.

```lean
public theorem gaussianRationals_isVariety :
    IsVariety ℚ gaussianRationalsToRat
```

**`AlgebraicGeometry.gaussianRationals_product_reducible`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean, line 310](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean#L310). The attribute's comment: “the product is reducible”.

> The product `Spec ℚ(i) ×_{Spec ℚ} Spec ℚ(i)` is reducible.

```lean
public theorem gaussianRationals_product_reducible :
    ¬ IrreducibleSpace
      (pullback gaussianRationalsToRat gaussianRationalsToRat : Scheme)
```

**`AlgebraicGeometry.gaussianRationals_product_not_isVariety`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean, line 343](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean#L343). The attribute's comment: “the product is not a variety”.

> The product of these two varieties is not a variety.

```lean
public theorem gaussianRationals_product_not_isVariety :
    ¬ IsVariety ℚ
      (pullback.fst gaussianRationalsToRat gaussianRationalsToRat ≫
        gaussianRationalsToRat)
```

**`AlgebraicGeometry.gaussianRationals_product_iso_coprod`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean, line 351](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean#L351). The attribute's comment: “the product is two copies of the factor”.

> The product is isomorphic to two disjoint copies of `Spec ℚ(i)`.

```lean
public theorem gaussianRationals_product_iso_coprod :
    Nonempty ((pullback gaussianRationalsToRat gaussianRationalsToRat) ≅
      (Spec (.of GaussianRationals) ⨿ Spec (.of GaussianRationals)))
```

## Tag 05P3, a lemma

[Tag 05P3](https://stacks.math.columbia.edu/tag/05P3) in the Stacks Project.

**`AlgebraicGeometry.isVariety_pullback`**, an instance in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean, line 82](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Variety/Defs/Product.lean#L82).

> **Stacks Project, Tag 05P3.** The fibre product of two varieties over an
> algebraically closed field is a variety.

```lean
public instance isVariety_pullback (k : Type u) [Field k] [IsAlgClosed k]
    {X Y : Scheme.{u}} (f : X ⟶ Spec (.of k)) (g : Y ⟶ Spec (.of k))
    [IsVariety k f] [IsVariety k g] :
    IsVariety k (pullback.fst f g ≫ f)
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 33.3, Tag 020C](https://stacks.math.columbia.edu/tag/020C)
- [AxiomMath/Stacks at d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e)
