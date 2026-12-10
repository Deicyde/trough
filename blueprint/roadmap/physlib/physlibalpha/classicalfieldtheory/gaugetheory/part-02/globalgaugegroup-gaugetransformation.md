---
declaration: module
origin: cited
lean: GlobalGaugeGroup.GaugeTransform, GlobalGaugeGroup.GaugeTransform.instFunLike, GlobalGaugeGroup.GaugeTransform.ext, GlobalGaugeGroup.GaugeTransform.continuous, GlobalGaugeGroup.GaugeTransform.proj_apply, GlobalGaugeGroup.GaugeTransform.map_op_smul, GlobalGaugeGroup.GaugeTransform.fiberMap, GlobalGaugeGroup.GaugeTransform.mk_fiberMap
statement: formalized
proof: formalized
---

# Gauge transformations of principal bundles

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.GaugeTransformation`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean): 38 declarations, 23 with a docstring.

> Gauge transformations of an arbitrary principal `G`-bundle for a global gauge group `G`, their
> identification with adjoint-equivariant maps to `G`, and specialization to the trivial bundle over
> Minkowski spacetime.

## i. Overview

> Geometrically, a gauge theory with global gauge group `G` over a base space `B` is described by a
> principal `G`-bundle `P → B`, formalized here using `TauCeti.PrincipalBundle G.toSubgroup P`.
> A *gauge transformation* of `P` is a continuous, fiber-preserving map of the total space that
> commutes with the right action of `G` (`GlobalGaugeGroup.GaugeTransform`).
>
> Because each fiber of a principal bundle is a `G`-torsor, any gauge transformation `f` is uniquely
> determined by the continuous map `f.toEquivariantMap : TotalSpace G.toSubgroup P → G.toSubgroup`
> defined via `TauCeti.PrincipalBundle.division`, sending `z` to the unique group element carrying
> `z` to `f z`. This map is adjoint-equivariant, `φ (z <• g) = g⁻¹ * φ z * g`, and conversely every
> continuous adjoint-equivariant map defines a gauge transformation. From this correspondence, every
> gauge transformation automatically has a continuous inverse, so `G.GaugeTransform P` forms a group
> acting by homeomorphisms on the total space.
>
> Minkowski spacetime `SpaceTime d` is contractible, so every principal `G`-bundle over it is
> isomorphic to the canonical trivial bundle `G.TrivialBundle d := Bundle.Trivial (SpaceTime d)
> G.toSubgroup` (which is principal by `TauCeti.PrincipalBundle.trivial`). On `G.TrivialBundle d`,
> `GlobalGaugeGroup.GaugeTransform.trivialEquiv` identifies gauge transformations with continuous
> maps `U : C(SpaceTime d, G.toSubgroup)` under pointwise multiplication. Those
> differentiable as maps into matrices form a subgroup,
> `GlobalGaugeGroup.differentiableLocalGaugeTransforms`. For these, the right logarithmic
> derivative `(∂_v U) U⁻¹`, the term by which `U` shifts a gauge field, takes values in the Lie
> algebra (`GlobalGaugeGroup.rightLogDeriv`) and obeys the cocycle law
> `∂(U V) (U V)⁻¹ = (∂U) U⁻¹ + U ((∂V) V⁻¹) U⁻¹`.

## ii. Key results

> - `GlobalGaugeGroup.GaugeTransform` : continuous, fiber-preserving, `G`-equivariant maps of a
>   principal `G`-bundle.
> - `GlobalGaugeGroup.GaugeTransform.toEquivariantMap` : the continuous adjoint-equivariant map
>   `TotalSpace G.toSubgroup P → G.toSubgroup` associated to a gauge transformation via
>   `TauCeti.PrincipalBundle.division`.
> - `GlobalGaugeGroup.GaugeTransform.ofEquivariantMap` : the gauge transformation determined by a
>   continuous adjoint-equivariant map.
> - `GlobalGaugeGroup.GaugeTransform.instGroup` : the group structure on gauge transformations.
> - `GlobalGaugeGroup.TrivialBundle` : the canonical trivial principal `G`-bundle over spacetime.
> - `GlobalGaugeGroup.GaugeTransform.trivialEquiv` : the group isomorphism between gauge
>   transformations of `G.TrivialBundle d` and continuous local gauge transformations
>   `C(SpaceTime d, G.toSubgroup)`.
> - `GlobalGaugeGroup.differentiableLocalGaugeTransforms` : the subgroup of local gauge
>   transformations that are differentiable as maps into matrices.
> - `GlobalGaugeGroup.rightLogDeriv` : the right logarithmic derivative `(∂_v U) U⁻¹`, valued in
>   the Lie algebra.
> - `GlobalGaugeGroup.rightLogDeriv_mul` : its cocycle law.
> - `GlobalGaugeGroup.smoothLocalGaugeTransforms` : the subgroup of local gauge transformations
>   that are smooth as maps into matrices.
> - `GlobalGaugeGroup.contDiff_rightLogDeriv` : for a smooth gauge transformation, the right
>   logarithmic derivative is smooth in the spacetime point and direction.

## iv. References

> * D. Bleecker, *Gauge Theory and Variational Principles*, Addison-Wesley, 1981,
>   Chapter 3, §3.2. [ref: bleecker\_1981]

## A. Gauge transformations of a principal bundle

**`GlobalGaugeGroup.GaugeTransform`**, a structure, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L103).

> A gauge transformation of a principal `G`-bundle `P → B`: a continuous, fiber-preserving map
> of the total space that commutes with the right action of `G`.

```lean
structure GaugeTransform (G : GlobalGaugeGroup κ) {B : Type*} [TopologicalSpace B]
    (P : B → Type*) [TopologicalSpace (TotalSpace G.toSubgroup P)]
    [∀ b, TopologicalSpace (P b)] [FiberBundle G.toSubgroup P]
    [∀ b, MulAction G.toSubgroupᵐᵒᵖ (P b)] [PrincipalBundle G.toSubgroup P] where
  /-- The underlying map on the total space. -/
  toFun : TotalSpace G.toSubgroup P → TotalSpace G.toSubgroup P
  /-- The map is continuous. -/
  continuous_toFun : Continuous toFun
  /-- The map preserves fibers. -/
  proj_toFun : ∀ z, (toFun z).proj = z.proj
  /-- The map commutes with the right action of `G`. -/
  map_op_smul' : ∀ z (g : G.toSubgroup), toFun (z <• g) = toFun z <• g
```

**`GlobalGaugeGroup.GaugeTransform.instFunLike`**, an instance, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L123).

```lean
instance instFunLike :
    FunLike (G.GaugeTransform P) (TotalSpace G.toSubgroup P) (TotalSpace G.toSubgroup P)
```

**`GlobalGaugeGroup.GaugeTransform.ext`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L129).

```lean
lemma ext {f₁ f₂ : G.GaugeTransform P} (h : ∀ z, f₁ z = f₂ z) : f₁ = f₂
```

**`GlobalGaugeGroup.GaugeTransform.continuous`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L133).

> A gauge transformation is continuous.

```lean
lemma continuous (f : G.GaugeTransform P) : Continuous f
```

**`GlobalGaugeGroup.GaugeTransform.proj_apply`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L137).

```lean
lemma proj_apply (f : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P) :
    (f z).proj = z.proj
```

**`GlobalGaugeGroup.GaugeTransform.map_op_smul`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L142).

```lean
lemma map_op_smul (f : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P) (g : G.toSubgroup) :
    f (z <• g) = f z <• g
```

**`GlobalGaugeGroup.GaugeTransform.fiberMap`**, a def, [line 147](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L147).

> The fiberwise action of a gauge transformation `f` on the fiber `P b`.

```lean
def fiberMap (f : G.GaugeTransform P) (b : B) (p : P b) : P b
```

**`GlobalGaugeGroup.GaugeTransform.mk_fiberMap`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L150).

```lean
lemma mk_fiberMap (f : G.GaugeTransform P) (b : B) (p : P b) :
    (⟨b, f.fiberMap b p⟩ : TotalSpace G.toSubgroup P) = f ⟨b, p⟩
```

## B. Correspondence with adjoint-equivariant maps

**`GlobalGaugeGroup.GaugeTransform.toEquivariantMap`**, a def, [line 162](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L162).

> The map `TotalSpace G.toSubgroup P → G.toSubgroup` associated to a gauge transformation `f`,
> sending `z` to the unique element of `G` carrying `z` to `f z`.

```lean
noncomputable def toEquivariantMap (f : G.GaugeTransform P)
    (z : TotalSpace G.toSubgroup P) : G.toSubgroup
```

**`GlobalGaugeGroup.GaugeTransform.op_smul_toEquivariantMap`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L168).

> Acting on `z` on the right by `f.toEquivariantMap z` recovers `f z`.

```lean
lemma op_smul_toEquivariantMap (f : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P) :
    z <• f.toEquivariantMap z = f z
```

**`GlobalGaugeGroup.GaugeTransform.toEquivariantMap_eq_iff`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L175).

> Characterization of `f.toEquivariantMap z`: it is the unique `g` with `z <• g = f z`.

```lean
lemma toEquivariantMap_eq_iff (f : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P)
    (g : G.toSubgroup) :
    f.toEquivariantMap z = g ↔ z <• g = f z
```

**`GlobalGaugeGroup.GaugeTransform.toEquivariantMap_op_smul`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L184).

> The map `f.toEquivariantMap` is adjoint-equivariant: `φ (z <• g) = g⁻¹ * φ z * g`.

```lean
lemma toEquivariantMap_op_smul (f : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P)
    (g : G.toSubgroup) :
    f.toEquivariantMap (z <• g) = g⁻¹ * f.toEquivariantMap z * g
```

**`GlobalGaugeGroup.GaugeTransform.continuous_toEquivariantMap`**, a lemma, [line 197](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L197).

> The adjoint-equivariant map associated to a gauge transformation is continuous.

```lean
lemma continuous_toEquivariantMap (f : G.GaugeTransform P) :
    Continuous f.toEquivariantMap
```

**`GlobalGaugeGroup.GaugeTransform.ofEquivariantMap`**, a def, [line 210](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L210).

> A continuous adjoint-equivariant map `φ : TotalSpace G.toSubgroup P → G.toSubgroup` defines a
> gauge transformation `z ↦ z <• φ z`.

```lean
def ofEquivariantMap (φ : TotalSpace G.toSubgroup P → G.toSubgroup) (hφ_cont : Continuous φ)
    (hφ_conj : ∀ z (g : G.toSubgroup), φ (z <• g) = g⁻¹ * φ z * g) : G.GaugeTransform P
```

**`GlobalGaugeGroup.GaugeTransform.ofEquivariantMap_apply`**, a lemma, [line 220](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L220).

```lean
lemma ofEquivariantMap_apply (φ : TotalSpace G.toSubgroup P → G.toSubgroup)
    (hφ_cont : Continuous φ) (hφ_conj : ∀ z (g : G.toSubgroup), φ (z <• g) = g⁻¹ * φ z * g)
    (z : TotalSpace G.toSubgroup P) :
    ofEquivariantMap φ hφ_cont hφ_conj z = z <• φ z
```

**`GlobalGaugeGroup.GaugeTransform.ofEquivariantMap_toEquivariantMap`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L226).

```lean
lemma ofEquivariantMap_toEquivariantMap (f : G.GaugeTransform P) :
    ofEquivariantMap f.toEquivariantMap f.continuous_toEquivariantMap f.toEquivariantMap_op_smul =
      f
```

**`GlobalGaugeGroup.GaugeTransform.toEquivariantMap_ofEquivariantMap`**, a lemma, [line 232](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L232).

```lean
lemma toEquivariantMap_ofEquivariantMap (φ : TotalSpace G.toSubgroup P → G.toSubgroup)
    (hφ_cont : Continuous φ) (hφ_conj : ∀ z (g : G.toSubgroup), φ (z <• g) = g⁻¹ * φ z * g) :
    (ofEquivariantMap φ hφ_cont hφ_conj).toEquivariantMap = φ
```

## C. The gauge group structure

**`GlobalGaugeGroup.GaugeTransform.instGroup`**, an instance, [line 246](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L246).

> Gauge transformations of a principal `G`-bundle form a group under composition, with inverses
> constructed via the adjoint-equivariant map.

```lean
noncomputable instance instGroup : Group (G.GaugeTransform P)
```

**`GlobalGaugeGroup.GaugeTransform.one_apply`**, a lemma, [line 274](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L274).

```lean
lemma one_apply (z : TotalSpace G.toSubgroup P) :
    (1 : G.GaugeTransform P) z = z
```

**`GlobalGaugeGroup.GaugeTransform.mul_apply`**, a lemma, [line 278](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L278).

```lean
lemma mul_apply (f₁ f₂ : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P) :
    (f₁ * f₂) z = f₁ (f₂ z)
```

**`GlobalGaugeGroup.GaugeTransform.inv_apply`**, a lemma, [line 282](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L282).

```lean
lemma inv_apply (f : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P) :
    f⁻¹ z = z <• (f.toEquivariantMap z)⁻¹
```

**`GlobalGaugeGroup.GaugeTransform.toEquivariantMap_mul`**, a lemma, [line 286](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L286).

> The equivariant map of a composition of gauge transformations is the pointwise product.

```lean
lemma toEquivariantMap_mul (f₁ f₂ : G.GaugeTransform P) (z : TotalSpace G.toSubgroup P) :
    (f₁ * f₂).toEquivariantMap z = f₁.toEquivariantMap z * f₂.toEquivariantMap z
```

**`GlobalGaugeGroup.GaugeTransform.toHomeomorph`**, a def, [line 297](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L297).

> Every gauge transformation is a homeomorphism of the total space.

```lean
noncomputable def toHomeomorph (f : G.GaugeTransform P) :
    TotalSpace G.toSubgroup P ≃ₜ TotalSpace G.toSubgroup P
```

## D. The trivial principal bundle over spacetime

**`GlobalGaugeGroup.TrivialBundle`**, an abbrev, [line 320](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L320).

> The trivial principal `G`-bundle `SpaceTime d × G` over spacetime, whose fiber over each
> point is a copy of the global gauge group `G`.

```lean
abbrev TrivialBundle (G : GlobalGaugeGroup κ) (d : ℕ) : SpaceTime d → Type
```

**`GlobalGaugeGroup.GaugeTransform.ofContinuousMap`**, a def, [line 330](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L330).

> The gauge transformation of the trivial principal bundle determined by a continuous local
> gauge transformation `U : C(SpaceTime d, G.toSubgroup)`, acting by left multiplication
> `(x, p) ↦ (x, U x * p)` in each fiber.

```lean
def ofContinuousMap (U : C(SpaceTime d, G.toSubgroup)) :
    G.GaugeTransform (G.TrivialBundle d)
```

**`GlobalGaugeGroup.GaugeTransform.ofContinuousMap_apply`**, a lemma, [line 347](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L347).

```lean
lemma ofContinuousMap_apply (U : C(SpaceTime d, G.toSubgroup)) (x : SpaceTime d)
    (p : G.toSubgroup) :
    ofContinuousMap U ⟨x, p⟩ = ⟨x, U x * p⟩
```

**`GlobalGaugeGroup.GaugeTransform.trivialEquiv`**, a def, [line 353](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L353).

> The group isomorphism between gauge transformations of the trivial principal bundle over
> spacetime and continuous local gauge transformations `C(SpaceTime d, G.toSubgroup)`.

```lean
noncomputable def trivialEquiv :
    G.GaugeTransform (G.TrivialBundle d) ≃* C(SpaceTime d, G.toSubgroup)
```

**`GlobalGaugeGroup.GaugeTransform.trivialEquiv_apply`**, a lemma, [line 382](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L382).

```lean
lemma trivialEquiv_apply (f : G.GaugeTransform (G.TrivialBundle d)) (x : SpaceTime d) :
    trivialEquiv f x = (f ⟨x, 1⟩).snd
```

**`GlobalGaugeGroup.GaugeTransform.trivialEquiv_symm_apply`**, a lemma, [line 386](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L386).

```lean
lemma trivialEquiv_symm_apply (U : C(SpaceTime d, G.toSubgroup)) :
    trivialEquiv.symm U = ofContinuousMap U
```

## E. Differentiable local gauge transformations

**`GlobalGaugeGroup.differentiableLocalGaugeTransforms`**, a def, [line 406](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L406).

> The differentiable local gauge transformations: the continuous local gauge transformations
> `U : C(SpaceTime d, G.toSubgroup)` which are differentiable as maps into matrices. They form a
> subgroup, since products and inverses of differentiable maps into invertible matrices are
> differentiable.

```lean
def differentiableLocalGaugeTransforms : Subgroup C(SpaceTime d, G.toSubgroup)
```

**`GlobalGaugeGroup.rightLogDeriv`**, a def, [line 426](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L426).

> The right logarithmic derivative `v ↦ (∂_v U)(x) U(x)⁻¹` of a differentiable local gauge
> transformation `U` at `x`, a linear map from spacetime directions into the Lie algebra. It is
> the term by which `U` shifts a gauge field.

```lean
noncomputable def rightLogDeriv (U : G.differentiableLocalGaugeTransforms d) (x : SpaceTime d) :
    SpaceTime d →ₗ[ℝ] G.lieAlgebra
```

**`GlobalGaugeGroup.rightLogDeriv_val`**, a lemma, [line 434](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L434).

```lean
lemma rightLogDeriv_val (U : G.differentiableLocalGaugeTransforms d) (x v : SpaceTime d) :
    (rightLogDeriv U x v : Matrix κ κ ℂ) =
      fderiv ℝ (fun y => ((U.1 y).1 : Matrix κ κ ℂ)) x v * (↑(U.1 x).1⁻¹ : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.rightLogDeriv_one`**, a lemma, [line 441](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L441).

> The constant gauge transformation `1` has vanishing right logarithmic derivative.

```lean
lemma rightLogDeriv_one (x : SpaceTime d) :
    rightLogDeriv (1 : G.differentiableLocalGaugeTransforms d) x = 0
```

**`GlobalGaugeGroup.rightLogDeriv_mul`**, a lemma, [line 450](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L450).

> The cocycle law of the right logarithmic derivative,
> `∂(U V) (U V)⁻¹ = (∂U) U⁻¹ + U ((∂V) V⁻¹) U⁻¹`. It makes the shift of a gauge field by a
> gauge transformation compatible with composing gauge transformations.

```lean
lemma rightLogDeriv_mul (U V : G.differentiableLocalGaugeTransforms d) (x v : SpaceTime d) :
    rightLogDeriv (U * V) x v = rightLogDeriv U x v + G.adjoint (U.1 x) (rightLogDeriv V x v)
```

## F. Smooth local gauge transformations

**`GlobalGaugeGroup.contDiff_val_inv`**, a lemma, [line 479](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L479).

> Pointwise inversion of a smooth family of group elements is smooth as a matrix-valued map.

```lean
lemma contDiff_val_inv {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {g : E → G.toSubgroup} (hg : ContDiff ℝ ∞ fun e => ((g e).1 : Matrix κ κ ℂ)) :
    ContDiff ℝ ∞ fun e => (↑(g e).1⁻¹ : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.smoothLocalGaugeTransforms`**, a def, [line 489](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L489).

> Local gauge transformations that are smooth as matrix-valued functions on spacetime.

```lean
def smoothLocalGaugeTransforms : Subgroup C(SpaceTime d, G.toSubgroup)
```

**`GlobalGaugeGroup.toDifferentiableLocalGaugeTransform`**, a def, [line 501](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L501).

> The inclusion of smooth local gauge transformations into the differentiable subgroup.

```lean
noncomputable def toDifferentiableLocalGaugeTransform :
    G.smoothLocalGaugeTransforms d →* G.differentiableLocalGaugeTransforms d
```

**`GlobalGaugeGroup.contDiff_rightLogDeriv`**, a lemma, [line 506](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean#L506).

> For smooth `U`, the matrix `(∂_v U)(x) U(x)⁻¹` depends smoothly on `(x, v)`.

```lean
lemma contDiff_rightLogDeriv (U : G.smoothLocalGaugeTransforms d) :
    ContDiff ℝ ∞ fun p : SpaceTime d × SpaceTime d =>
      (rightLogDeriv (G.toDifferentiableLocalGaugeTransform d U) p.1 p.2 : Matrix κ κ ℂ)
```

## Depends on

- [Spacetime](../../../../physlib/spaceandtime/spacetime/basic.md)
- [The adjoint action of a global gauge group on its Lie algebra](../part-03/globalgaugegroup-liealgebra-adjoint.md)
- [Principal bundles](../../../mathematics/part-02/tauceti/part-03/topology-fiberbundle-principal-basic.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/GaugeTransformation.lean)
