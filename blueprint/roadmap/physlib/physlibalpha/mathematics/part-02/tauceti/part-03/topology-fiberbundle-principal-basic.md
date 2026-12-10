---
declaration: module
origin: cited
lean: Bundle.Trivialization.IsEquivariant, Bundle.Trivialization.snd_apply_smul, Bundle.Trivialization.apply_smul, Bundle.Trivialization.symm_apply_mul, Bundle.Trivialization.symm_apply_eq_smul, Bundle.Trivialization.coordChange_eq_mul, Bundle.Trivialization.coordChange_one_mul_coordChange_one, Equiv.symm_op_smul_of_equivariant
statement: formalized
proof: formalized
---

# Principal bundles

The module `PhyslibAlpha.Mathematics.TauCeti.Topology.FiberBundle.Principal.Basic`, [PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean): 41 declarations, 33 with a docstring; 1 private, not shown.

> Fibre bundles with model fibre a group `G`, whose fibres carry a right `G`-action respected by the
> trivializations of the atlas.

## i. Overview

> A principal `G`-bundle is a fibre bundle `P` with model fibre a group `G` with a topology, whose
> fibres carry right actions of `G`, such that every trivialization of its atlas intertwines the
> action on the fibres with right multiplication on `G`: over a point `b` of its base set,
>
> `e (p • g) = (b, (e p).2 * g)`.
>
> Right actions are encoded, as in Mathlib, by actions `MulAction Gᵐᵒᵖ (P b)` of the opposite group,
> with `p • g` written `MulOpposite.op g • p`. Principal structure is a mixin on Mathlib's
> fibre-bundle data, in the way `VectorBundle` is: the predicate
> `Bundle.Trivialization.IsEquivariant` is the analogue of `Bundle.Trivialization.IsLinear`, and the
> class `TauCeti.PrincipalBundle` asks for it on every trivialization of the atlas, not only on the
> preferred trivialization at each point. No second topology is put on the total space.
>
> From equivariance alone each fibre is a `G`-torsor: the action is free
> (`TauCeti.PrincipalBundle.smul_eq_smul_iff`) and transitive
> (`TauCeti.PrincipalBundle.isPretransitive`). The *division map*
> `TauCeti.PrincipalBundle.division G p q` is the unique `g` with `p • g = q`; in any equivariant
> trivialization whose base set contains the base point it reads `(e p).2⁻¹ * (e q).2`. Coordinate
> changes between equivariant trivializations are left multiplications,
> `e.coordChange e' b g = e.coordChange e' b 1 * g` (`Bundle.Trivialization.coordChange_eq_mul`), so
> the transition functions of a principal bundle are the `G`-valued functions
> `b ↦ e.coordChange e' b 1`. Continuity of the group operations is
> not part of the structure: assuming `ContinuousMul G`, the right action is jointly continuous on
> the total space (`Continuous.totalSpaceMk_smul`), and assuming `IsTopologicalGroup G`, the division
> map is continuous on pairs of points in a common fibre (`Continuous.division`); both are stated
> for continuous families over a varying base point, so that no cast between fibres is needed.
> Conversely to the local sections `b ↦ e⁻¹ (b, 1)` of an equivariant trivialization `e`, a section
> `σ` continuous on an open set `U` determines the equivariant trivialization
> `p ↦ (p.proj, division G (σ p.proj) p)` over `U`
> (`TauCeti.PrincipalBundle.trivializationOfSection`). The trivial bundle `Bundle.Trivial B G`
> with `G` acting by right multiplication is principal, with division map `(p, q) ↦ p⁻¹ * q`, and
> the pullback `f *ᵖ P` along a continuous map `f` is principal for the same right action on its
> fibres, with the same division map (`TauCeti.PrincipalBundle.pullback`).
>
> The fibres are not given Mathlib's multiplicative `Torsor` structure: its acting group is an
> `outParam`, and a group `G` is already a torsor for its own left action (`Group.instTorsor`), so
> the fibre `G` of the trivial bundle cannot also be a torsor for the right action of `Gᵐᵒᵖ`.

## ii. Key results

> - `Bundle.Trivialization.IsEquivariant` : a trivialization intertwining the right action on the
>   fibres with right multiplication on `G`.
> - `TauCeti.PrincipalBundle` : every trivialization of the atlas is equivariant.
> - `TauCeti.PrincipalBundle.division` : the division map of a principal bundle, with
>   `TauCeti.PrincipalBundle.smul_division` and `TauCeti.PrincipalBundle.division_eq_iff`.
> - `Bundle.Trivialization.coordChange_eq_mul` : transition maps are left multiplications.
> - `Bundle.Trivialization.coordChange_one_mul_coordChange_one` : the transition functions form a
>   cocycle.
> - `Continuous.totalSpaceMk_smul` and `Continuous.division` : continuity of the action and of the
>   division map.
> - `TauCeti.PrincipalBundle.trivializationOfSection` : the equivariant trivialization determined by
>   a continuous local section.
> - `TauCeti.PrincipalBundle.pullback` : the pullback of a principal bundle is a principal bundle.

## iv. References

> * Vendored from Tau Ceti, release `v4.36.0`, file
>   `TauCeti/Topology/FiberBundle/Principal/Basic.lean`, https://github.com/TauCetiProject/TauCeti.
> * D. Husemoller, *Fibre Bundles*, 3rd ed., Graduate Texts in Mathematics 20, Springer, 1994,
>   Chapter 4, §2–§3 (principal bundles and their translation function).
> * I. Kolář, P. W. Michor, J. Slovák, *Natural Operations in Differential Geometry*, Springer, 1993,
>   §10.1–§10.2 (principal fibre bundles and their transition functions).
> * S. Kobayashi, K. Nomizu, *Foundations of Differential Geometry I*, Interscience, 1963,
>   Chapter I, §5.

## A. Equivariant trivializations

**`Bundle.Trivialization.IsEquivariant`**, a class, [line 114](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L114).

> A trivialization `e` of a bundle with model fibre a group `G`, whose fibres carry right actions
> of `G`, is *equivariant* if over every point `b` of its base set it intertwines the right action on
> the fibre with right multiplication on `G`: `e (p • g) = (b, (e p).2 * g)`.

```lean
protected class IsEquivariant (e : Trivialization G (π G P)) : Prop where
  snd_apply_smul : ∀ b ∈ e.baseSet, ∀ (p : P b) (g : G), (e ⟨b, op g • p⟩).2 = (e ⟨b, p⟩).2 * g
```

**`Bundle.Trivialization.snd_apply_smul`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L121).

> An equivariant trivialization turns the right action on a fibre over its base set into right
> multiplication on the fibre coordinate.

```lean
lemma snd_apply_smul (hb : b ∈ e.baseSet) (p : P b) (g : G) :
    (e ⟨b, op g • p⟩).2 = (e ⟨b, p⟩).2 * g
```

**`Bundle.Trivialization.apply_smul`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L127).

> An equivariant trivialization sends `p • g` over a point `b` of its base set to
> `(b, (e p).2 * g)`.

```lean
lemma apply_smul (hb : b ∈ e.baseSet) (p : P b) (g : G) :
    e ⟨b, op g • p⟩ = (b, (e ⟨b, p⟩).2 * g)
```

**`Bundle.Trivialization.symm_apply_mul`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L133).

> The fibrewise inverse of an equivariant trivialization turns right multiplication on the fibre
> coordinate into the right action on a fibre over its base set.

```lean
lemma symm_apply_mul [∀ x, Nonempty (P x)] (hb : b ∈ e.baseSet) (v g : G) :
    e.symm b (v * g) = op g • e.symm b v
```

**`Bundle.Trivialization.symm_apply_eq_smul`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L139).

> The inverse of an equivariant trivialization sends `(b, g)` to `s • g`, where `s` is the point
> over `b` with fibre coordinate `1`.

```lean
lemma symm_apply_eq_smul (hb : b ∈ e.baseSet) (g : G) :
    e.toOpenPartialHomeomorph.symm (b, g) =
      ⟨(e.toOpenPartialHomeomorph.symm (b, 1)).proj,
        op g • (e.toOpenPartialHomeomorph.symm (b, 1)).2⟩
```

**`Bundle.Trivialization.coordChange_eq_mul`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L164).

> **Transition maps of equivariant trivializations are left multiplications.** Over a point of
> both base sets, the coordinate change between two equivariant trivializations is left
> multiplication by its value at `1`.

```lean
lemma coordChange_eq_mul (e' : Trivialization G (π G P)) [e'.IsEquivariant]
    (h : b ∈ e.baseSet) (h' : b ∈ e'.baseSet) (g : G) :
    e.coordChange e' b g = e.coordChange e' b 1 * g
```

**`Bundle.Trivialization.coordChange_one_mul_coordChange_one`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L174).

> **Transition functions of equivariant trivializations form a cocycle.** Over a point of the
> three base sets, the transition functions `b ↦ e.coordChange e' b 1` satisfy
> `c₂₃ * c₁₂ = c₁₃`.

```lean
lemma coordChange_one_mul_coordChange_one (e₁ e₂ e₃ : Trivialization G (π G P))
    [e₂.IsEquivariant] [e₃.IsEquivariant] (h₁ : b ∈ e₁.baseSet) (h₂ : b ∈ e₂.baseSet)
    (h₃ : b ∈ e₃.baseSet) :
    e₂.coordChange e₃ b 1 * e₁.coordChange e₂ b 1 = e₁.coordChange e₃ b 1
```

**`Equiv.symm_op_smul_of_equivariant`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L184).

> The inverse of an equivalence from `G` that intertwines right multiplication with a right
> action of `G` intertwines them too.

```lean
lemma Equiv.symm_op_smul_of_equivariant {G X : Type*} [Group G] [MulAction Gᵐᵒᵖ X]
    (e : G ≃ X) (he : ∀ v g : G, e (v * g) = op g • e v) (g : G) (x : X) :
    e.symm (op g • x) = e.symm x * g
```

## B. Principal bundles

**`TauCeti.PrincipalBundle`**, a class, [line 202](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L202).

> A *principal `G`-bundle* is a fibre bundle with model fibre a group `G` with a topology, whose
> fibres carry right actions of `G` (actions of `Gᵐᵒᵖ`), such that every trivialization of its
> atlas is equivariant: it turns the action on the fibres into right multiplication on `G`.
> Continuity of the group operations is not assumed; continuity results take `ContinuousMul G` or
> `IsTopologicalGroup G` as extra hypotheses.

```lean
class PrincipalBundle : Prop where
  isEquivariant_trivialization' :
    ∀ (e : Trivialization G (π G P)) [MemTrivializationAtlas e], e.IsEquivariant
```

**`TauCeti.PrincipalBundle.isEquivariant_trivialization`**, an instance, [line 209](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L209).

> Every trivialization of the atlas of a principal bundle is equivariant.

```lean
instance (priority := 100) isEquivariant_trivialization [PrincipalBundle G P]
    (e : Trivialization G (π G P)) [MemTrivializationAtlas e] : e.IsEquivariant
```

### B.1. The fibres are torsors

**`TauCeti.PrincipalBundle.smul_eq_smul_iff`**, a lemma, [line 219](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L219).

> **The action on a fibre is free.**

```lean
lemma smul_eq_smul_iff {p : P b} {g h : G} : op g • p = op h • p ↔ g = h
```

**`TauCeti.PrincipalBundle.smul_eq_self_iff`**, a lemma, [line 227](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L227).

> An element of `G` fixes a point of a fibre only if it is `1`.

```lean
lemma smul_eq_self_iff {p : P b} {g : G} : op g • p = p ↔ g = 1
```

**`TauCeti.PrincipalBundle.division`**, a def, [line 237](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L237).

> The division map of a principal bundle: for points `p` and `q` of the fibre over `b`, the unique
> `g : G` with `p • g = q` (`TauCeti.PrincipalBundle.smul_division`,
> `TauCeti.PrincipalBundle.division_eq_iff`). In any equivariant trivialization whose base set
> contains `b` it reads `(e p).2⁻¹ * (e q).2`
> (`TauCeti.PrincipalBundle.division_eq_of_mem_baseSet`). The group `G` is explicit, since the fibres
> alone do not determine it.

```lean
noncomputable def division (p q : P b) : G
```

**`TauCeti.PrincipalBundle.smul_division`**, a lemma, [line 242](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L242).

> The division map of `p` and `q` carries `p` to `q`.

```lean
lemma smul_division (p q : P b) : op (division G p q) • p = q
```

**`TauCeti.PrincipalBundle.division_eq_iff`**, a lemma, [line 246](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L246).

> The division map of `p` and `q` is the unique `g` with `p • g = q`.

```lean
lemma division_eq_iff {p q : P b} {g : G} : division G p q = g ↔ op g • p = q
```

**`TauCeti.PrincipalBundle.isPretransitive`**, an instance, [line 251](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L251).

> **The action on a fibre is transitive.**

```lean
instance isPretransitive (b : B) : MulAction.IsPretransitive Gᵐᵒᵖ (P b)
```

**`TauCeti.PrincipalBundle.division_eq_of_mem_baseSet`**, a lemma, [line 255](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L255).

> The division map read in an equivariant trivialization `e` whose base set contains `b`.

```lean
lemma division_eq_of_mem_baseSet {e : Trivialization G (π G P)} [e.IsEquivariant]
    (hb : b ∈ e.baseSet) (p q : P b) : division G p q = (e ⟨b, p⟩).2⁻¹ * (e ⟨b, q⟩).2
```

**`TauCeti.PrincipalBundle.division_self`**, a lemma, [line 261](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L261).

```lean
lemma division_self (p : P b) : division G p p = 1
```

**`TauCeti.PrincipalBundle.division_smul_right`**, a lemma, [line 265](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L265).

```lean
lemma division_smul_right (p q : P b) (g : G) : division G p (op g • q) = division G p q * g
```

**`TauCeti.PrincipalBundle.division_smul_left`**, a lemma, [line 269](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L269).

```lean
lemma division_smul_left (p q : P b) (g : G) : division G (op g • p) q = g⁻¹ * division G p q
```

**`TauCeti.PrincipalBundle.division_mul_division`**, a lemma, [line 274](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L274).

```lean
lemma division_mul_division (p q r : P b) : division G p q * division G q r = division G p r
```

**`TauCeti.PrincipalBundle.inv_division`**, a lemma, [line 279](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L279).

```lean
lemma inv_division (p q : P b) : (division G p q)⁻¹ = division G q p
```

### B.2. The trivial principal bundle

**`TauCeti.PrincipalBundle.trivial`**, an instance, [line 288](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L288).

> The trivial bundle `B × G`, with `G` acting on the fibres by right multiplication, is a
> principal `G`-bundle.

```lean
instance PrincipalBundle.trivial (B G : Type*) [TopologicalSpace B] [Group G] [TopologicalSpace G] :
    PrincipalBundle G (Bundle.Trivial B G)
```

**`TauCeti.PrincipalBundle.division_trivial`**, a lemma, [line 296](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L296).

> On the trivial principal bundle the division map is `(p, q) ↦ p⁻¹ * q`.

```lean
lemma PrincipalBundle.division_trivial {B G : Type*} [TopologicalSpace B] [Group G]
    [TopologicalSpace G] {b : B} (p q : Bundle.Trivial B G b) :
    PrincipalBundle.division G p q = p⁻¹ * q
```

## C. Continuity of the action and of the division map

**`ContinuousWithinAt.totalSpaceMk_smul`**, a lemma, [line 316](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L316).

> **The right action of a principal bundle is continuous**, for a continuous family of points
> `p x` of the total space over a varying base point and a continuous family `g x` of group
> elements.

```lean
lemma ContinuousWithinAt.totalSpaceMk_smul [ContinuousMul G]
    (hp : ContinuousWithinAt (fun x ↦ TotalSpace.mk' G (f x) (p x)) s x₀)
    (hg : ContinuousWithinAt g s x₀) :
    ContinuousWithinAt (fun x ↦ TotalSpace.mk' G (f x) (op (g x) • p x)) s x₀
```

**`ContinuousAt.totalSpaceMk_smul`**, a lemma, [line 338](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L338).

> The right action of a principal bundle is continuous at a point: `x ↦ ⟨f x, p x • g x⟩` is
> continuous at `x₀` when `x ↦ ⟨f x, p x⟩` and `g` are.

```lean
lemma ContinuousAt.totalSpaceMk_smul [ContinuousMul G]
    (hp : ContinuousAt (fun x ↦ TotalSpace.mk' G (f x) (p x)) x₀) (hg : ContinuousAt g x₀) :
    ContinuousAt (fun x ↦ TotalSpace.mk' G (f x) (op (g x) • p x)) x₀
```

**`ContinuousOn.totalSpaceMk_smul`**, a lemma, [line 346](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L346).

> The right action of a principal bundle is continuous on a set: `x ↦ ⟨f x, p x • g x⟩` is
> continuous on `s` when `x ↦ ⟨f x, p x⟩` and `g` are.

```lean
lemma ContinuousOn.totalSpaceMk_smul [ContinuousMul G]
    (hp : ContinuousOn (fun x ↦ TotalSpace.mk' G (f x) (p x)) s) (hg : ContinuousOn g s) :
    ContinuousOn (fun x ↦ TotalSpace.mk' G (f x) (op (g x) • p x)) s
```

**`Continuous.totalSpaceMk_smul`**, a lemma, [line 353](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L353).

> The right action of a principal bundle is continuous: `x ↦ ⟨f x, p x • g x⟩` is continuous
> when `x ↦ ⟨f x, p x⟩` and `g` are.

```lean
lemma Continuous.totalSpaceMk_smul [ContinuousMul G]
    (hp : Continuous fun x ↦ TotalSpace.mk' G (f x) (p x)) (hg : Continuous g) :
    Continuous fun x ↦ TotalSpace.mk' G (f x) (op (g x) • p x)
```

**`TauCeti.PrincipalBundle.continuousSMul_totalSpace`**, an instance, [line 359](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L359).

> The fibrewise right action is continuous on the total space.

```lean
instance TauCeti.PrincipalBundle.continuousSMul_totalSpace [ContinuousMul G] :
    ContinuousSMul Gᵐᵒᵖ (TotalSpace G P)
```

**`ContinuousWithinAt.division`**, a lemma, [line 368](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L368).

> **The division map of a principal bundle is continuous**, for two continuous families of points
> `p x` and `q x` of the total space lying over a common varying base point `f x`.

```lean
lemma ContinuousWithinAt.division [IsTopologicalGroup G]
    (hp : ContinuousWithinAt (fun x ↦ TotalSpace.mk' G (f x) (p x)) s x₀)
    (hq : ContinuousWithinAt (fun x ↦ TotalSpace.mk' G (f x) (q x)) s x₀) :
    ContinuousWithinAt (fun x ↦ division G (p x) (q x)) s x₀
```

**`ContinuousAt.division`**, a lemma, [line 386](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L386).

> The division map of a principal bundle is continuous at a point: `x ↦ division G (p x) (q x)`
> is continuous at `x₀` when `x ↦ ⟨f x, p x⟩` and `x ↦ ⟨f x, q x⟩` are.

```lean
lemma ContinuousAt.division [IsTopologicalGroup G]
    (hp : ContinuousAt (fun x ↦ TotalSpace.mk' G (f x) (p x)) x₀)
    (hq : ContinuousAt (fun x ↦ TotalSpace.mk' G (f x) (q x)) x₀) :
    ContinuousAt (fun x ↦ division G (p x) (q x)) x₀
```

**`ContinuousOn.division`**, a lemma, [line 395](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L395).

> The division map of a principal bundle is continuous on a set: `x ↦ division G (p x) (q x)`
> is continuous on `s` when `x ↦ ⟨f x, p x⟩` and `x ↦ ⟨f x, q x⟩` are.

```lean
lemma ContinuousOn.division [IsTopologicalGroup G]
    (hp : ContinuousOn (fun x ↦ TotalSpace.mk' G (f x) (p x)) s)
    (hq : ContinuousOn (fun x ↦ TotalSpace.mk' G (f x) (q x)) s) :
    ContinuousOn (fun x ↦ division G (p x) (q x)) s
```

**`Continuous.division`**, a lemma, [line 403](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L403).

> The division map of a principal bundle is continuous: `x ↦ division G (p x) (q x)` is
> continuous when `x ↦ ⟨f x, p x⟩` and `x ↦ ⟨f x, q x⟩` are.

```lean
lemma Continuous.division [IsTopologicalGroup G]
    (hp : Continuous fun x ↦ TotalSpace.mk' G (f x) (p x))
    (hq : Continuous fun x ↦ TotalSpace.mk' G (f x) (q x)) :
    Continuous fun x ↦ division G (p x) (q x)
```

## D. Trivializations from local sections

**`TauCeti.PrincipalBundle.trivializationOfSection`**, a def, [line 420](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L420).

> The trivialization of a principal bundle determined by a section `σ` continuous on an open set
> `U`: it sends `p` over `b ∈ U` to `(b, g)`, where `g` is the division map of `σ b` and `p`, and its
> inverse sends `(b, g)` to `σ b • g`. It is equivariant
> (`TauCeti.PrincipalBundle.isEquivariant_trivializationOfSection`).

```lean
noncomputable def trivializationOfSection : Trivialization G (π G P)
```

**`TauCeti.PrincipalBundle.trivializationOfSection_apply`**, a lemma, [line 444](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L444).

```lean
lemma trivializationOfSection_apply (p : TotalSpace G P) :
    trivializationOfSection σ hU hσ p = (p.proj, division G (σ p.proj) p.2)
```

**`TauCeti.PrincipalBundle.trivializationOfSection_symm_apply`**, a lemma, [line 449](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L449).

```lean
lemma trivializationOfSection_symm_apply (x : B × G) :
    (trivializationOfSection σ hU hσ).toOpenPartialHomeomorph.symm x = ⟨x.1, op x.2 • σ x.1⟩
```

**`TauCeti.PrincipalBundle.baseSet_trivializationOfSection`**, a lemma, [line 454](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L454).

```lean
lemma baseSet_trivializationOfSection : (trivializationOfSection σ hU hσ).baseSet = U
```

**`TauCeti.PrincipalBundle.isEquivariant_trivializationOfSection`**, an instance, [line 458](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L458).

> The trivialization determined by a local section is equivariant.

```lean
instance isEquivariant_trivializationOfSection :
    (trivializationOfSection σ hU hσ).IsEquivariant
```

## E. Pullbacks

**`Bundle.Trivialization.isEquivariant_pullback`**, an instance, [line 472](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L472).

> The pullback of an equivariant trivialization is equivariant.

```lean
instance Bundle.Trivialization.isEquivariant_pullback (e : Trivialization G (π G P))
    [e.IsEquivariant] (f : K) : (e.pullback f).IsEquivariant
```

**`TauCeti.PrincipalBundle.pullback`**, an instance, [line 480](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L480).

> **The pullback of a principal bundle is a principal bundle.** For a continuous map
> `f : B' → B`, the pullback `f *ᵖ P` of a principal `G`-bundle `P` is a principal `G`-bundle: its
> fibre over `x` is the fibre of `P` over `f x` with the same right action, and every trivialization
> of its atlas is the pullback of an equivariant trivialization of `P`.

```lean
instance TauCeti.PrincipalBundle.pullback (f : K) : PrincipalBundle G ((f : B' → B) *ᵖ P)
```

**`TauCeti.PrincipalBundle.division_pullback`**, a lemma, [line 489](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean#L489).

> The division map of the pullback of a principal bundle is the division map of the bundle:
> both are characterized by the same equation `p • g = q` in the fibre of `P` over `f x`.

```lean
lemma TauCeti.PrincipalBundle.division_pullback (f : K) {x : B'} (p q : ((f : B' → B) *ᵖ P) x) :
    division G p q = division G (P := P) (b := f x) p q
```

## Depends on

- [Fibrewise actions on total spaces](../part-01/algebra-group-action-totalspace.md)
- [Pullbacks of fibre bundles](topology-fiberbundle-pullback.md)

## Sources

- [PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Topology/FiberBundle/Principal/Basic.lean)
