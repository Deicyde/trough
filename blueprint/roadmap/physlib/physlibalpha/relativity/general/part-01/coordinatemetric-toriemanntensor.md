---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.toRiemannTensor, GeneralRelativity.CoordinateMetric.toRiemannTensor_tensor, GeneralRelativity.CoordinateMetric.toRiemannTensorOfC2, GeneralRelativity.CoordinateMetric.toRiemannTensorOfC2_tensor, GeneralRelativity.CoordinateMetric.toRiemannTensorOfC2_eq_flat_of_const, GeneralRelativity.CoordinateMetric.toRiemannTensorOfLocallyConst, GeneralRelativity.CoordinateMetric.toRiemannTensorOfLocallyConst_tensor, GeneralRelativity.CoordinateMetric.toRiemannTensorOfLocallyConst_eq_flat
statement: formalized
proof: formalized
---

# Covariant Riemann tensor of a coordinate metric

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.ToRiemannTensor`, [PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean): 10 declarations, 10 with a docstring.

> The covariant curvature of a regular `C²` coordinate metric satisfies all algebraic symmetries of
> the Riemann tensor and vanishes for constant and Minkowski metrics. This file sits in the
> `CoordinateMetric` hierarchy: it packages the coordinate curvature as a `RiemannTensor` from
> `General/Riemann/Basic.lean`, and does not extend the abstract Riemann API itself.

## i. Overview

> The covariant curvature of a `C²` metric satisfies the algebraic symmetries expected of a Riemann
> tensor, so it can be handed to the abstract API as a `RiemannTensor`: lowering the first index
> gives `R_{ρσμν}`, which automatically has last-pair antisymmetry and the first (algebraic) Bianchi
> identity. For any `C²` metric in the interior of its regular domain, Schwarz
> symmetry of mixed second derivatives establishes pair-exchange symmetry as well, so the covariant
> curvature forms a full `RiemannTensor`. For any locally constant metric—including constant metrics
> and flat `(1 + d)`-dimensional Minkowski spacetime—the Riemann curvature reduces identically to
> `RiemannTensor.flat`.

## ii. Key results

> - `CoordinateMetric.toRiemannTensor`, `CoordinateMetric.toRiemannTensor_tensor` : covariant
>   Riemann tensor of a coordinate metric given pair symmetry and the first Bianchi identity.
> - `CoordinateMetric.toRiemannTensorOfC2`, `CoordinateMetric.toRiemannTensorOfC2_tensor`,
>   `CoordinateMetric.toRiemannTensorOfC2_eq_flat_of_const` : covariant Riemann tensor of a regular
>   `C²` coordinate metric and its reduction to flat spacetime for locally constant metrics.
> - `CoordinateMetric.toRiemannTensorOfLocallyConst`,
>   `CoordinateMetric.toRiemannTensorOfLocallyConst_tensor`,
>   `CoordinateMetric.toRiemannTensorOfLocallyConst_eq_flat` : vanishing Riemann curvature of any
>   locally constant metric.
> - `CoordinateMetric.const_toRiemannTensorOfLocallyConst_eq_flat`,
>   `CoordinateMetric.minkowski_toRiemannTensorOfC2_eq_flat` : vanishing curvature of constant and
>   Minkowski metrics on `SpaceTime d`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Curvature. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. Covariant Riemann tensor of a coordinate metric

> The covariant curvature `R_{ρσμν}` of a coordinate metric forms a `RiemannTensor` whenever pair
> symmetry and the first Bianchi identity hold—in particular for any `C²` metric in the interior of
> its regular domain, or any locally constant metric.

**`GeneralRelativity.CoordinateMetric.toRiemannTensor`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L82).

> Covariant `RiemannTensor` of a coordinate metric at a spacetime point when pair symmetry and
> the first Bianchi identity hold.

```lean
noncomputable def toRiemannTensor {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hpair : {C.covariantRiemann x | ρ σ μ ν = C.covariantRiemann x | μ ν ρ σ}ᵀ)
    (hbianchi : {C.covariantRiemann x | ρ σ μ ν + C.covariantRiemann x | ρ μ ν σ +
      C.covariantRiemann x | ρ ν σ μ}ᵀ = 0) : RiemannTensor d
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensor_tensor`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L93).

> The underlying tensor of `toRiemannTensor` equals the covariant coordinate curvature.

```lean
lemma toRiemannTensor_tensor {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hpair : {C.covariantRiemann x | ρ σ μ ν = C.covariantRiemann x | μ ν ρ σ}ᵀ)
    (hbianchi : {C.covariantRiemann x | ρ σ μ ν + C.covariantRiemann x | ρ μ ν σ +
      C.covariantRiemann x | ρ ν σ μ}ᵀ = 0) :
    (C.toRiemannTensor x hpair hbianchi).tensor = C.covariantRiemann x
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensorOfC2`**, a def, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L102).

> Covariant `RiemannTensor` of a `C²` coordinate metric in the interior of its regular domain,
> with pair symmetry established from Schwarz mixed-derivative symmetry.

```lean
noncomputable def toRiemannTensorOfC2 {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    RiemannTensor d
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensorOfC2_tensor`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L112).

> The underlying tensor of `toRiemannTensorOfC2` equals the covariant coordinate curvature.

```lean
lemma toRiemannTensorOfC2_tensor {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    (C.toRiemannTensorOfC2 hdom hgC2).tensor = C.covariantRiemann x
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensorOfC2_eq_flat_of_const`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L120).

> The covariant Riemann tensor of a locally constant `C²` metric reduces to
> `RiemannTensor.flat`.

```lean
lemma toRiemannTensorOfC2_eq_flat_of_const {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) :
    C.toRiemannTensorOfC2 hdom hgC2 = RiemannTensor.flat d
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensorOfLocallyConst`**, a def, [line 130](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L130).

> Covariant `RiemannTensor` of a locally constant metric, whose vanishing curvature agrees with
> `RiemannTensor.flat`.

```lean
noncomputable def toRiemannTensorOfLocallyConst {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) : RiemannTensor d
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensorOfLocallyConst_tensor`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L139).

> The underlying tensor of `toRiemannTensorOfLocallyConst` equals the covariant coordinate
> curvature.

```lean
lemma toRiemannTensorOfLocallyConst_tensor {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) :
    (C.toRiemannTensorOfLocallyConst x hg).tensor = C.covariantRiemann x
```

**`GeneralRelativity.CoordinateMetric.toRiemannTensorOfLocallyConst_eq_flat`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L145).

> The covariant Riemann tensor of a locally constant metric reduces to `RiemannTensor.flat`.

```lean
lemma toRiemannTensorOfLocallyConst_eq_flat {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) :
    C.toRiemannTensorOfLocallyConst x hg = RiemannTensor.flat d
```

### A.1. Constant and Minkowski spacetime examples

> Constant symmetric invertible metrics and the `(1 + d)`-dimensional Minkowski spacetime metric
> both have identically flat covariant Riemann curvature.

**`GeneralRelativity.CoordinateMetric.const_toRiemannTensorOfLocallyConst_eq_flat`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L162).

> Any constant symmetric invertible coordinate metric has flat covariant Riemann curvature.

```lean
lemma const_toRiemannTensorOfLocallyConst_eq_flat {d : ℕ}
    (G : ℝT[d, .down, .down]) (Ginv : ℝT[d, .up, .up])
    (hsymm : {G | μ ν = G | ν μ}ᵀ)
    (hinv : permT id (IsReindexing.auto) {G | μ ρ ⊗ Ginv | ρ ν}ᵀ =
      unitTensor (S := realLorentzTensor d) .up)
    (x : SpaceTime d) :
    (const G Ginv hsymm hinv).toRiemannTensorOfLocallyConst x
        (Filter.Eventually.of_forall fun _ => rfl) =
      RiemannTensor.flat d
```

**`GeneralRelativity.CoordinateMetric.minkowski_toRiemannTensorOfC2_eq_flat`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean#L174).

> The `(1 + d)`-dimensional Minkowski coordinate metric has flat covariant Riemann curvature.

```lean
lemma minkowski_toRiemannTensorOfC2_eq_flat (d : ℕ) (x : SpaceTime d) :
    (minkowski d).toRiemannTensorOfC2 (Filter.univ_mem : (minkowski d).domain ∈ nhds x)
        (fun i j => (contDiffAt_const : ContDiffAt ℝ 2 (fun _ => (minkowski d).gComp x i j) x)) =
      RiemannTensor.flat d
```

## Depends on

- [Covariant coordinate Riemann curvature](coordinatemetric-covariantriemann.md)
- [Covariant Riemann curvature tensor](../part-02/riemann-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/ToRiemannTensor.lean)
