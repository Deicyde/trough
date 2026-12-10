---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.einsteinComp, GeneralRelativity.CoordinateMetric.einsteinComp_def, GeneralRelativity.CoordinateMetric.einsteinComp_eq_einsteinOfRiemannComp, GeneralRelativity.CoordinateMetric.einsteinComp_symm, GeneralRelativity.CoordinateMetric.einsteinTensor, GeneralRelativity.CoordinateMetric.einsteinTensor_def, GeneralRelativity.CoordinateMetric.einsteinTensor_tensor, GeneralRelativity.CoordinateMetric.einsteinTensor_comp
statement: formalized
proof: formalized
---

# Einstein tensor of a coordinate metric

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Einstein`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean): 10 declarations, 10 with a docstring.

> Components of the Einstein tensor of a spacetime coordinate metric field.

## i. Overview

> Subtracting half the Ricci scalar times the metric from the Ricci tensor, `G\_\{σν} = Ric\_\{σν} -
> (1/2) R g\_\{σν}`, gives the Einstein tensor of a metric, whose vanishing is the vacuum Einstein
> equation. In coordinates both terms are components of the same metric, so the whole tensor is read
> off `ricciComp` and `ricciScalar` and needs no curvature data beyond the Christoffel symbols and
> their derivatives. A metric that is constant in a neighbourhood of a point has vanishing Einstein
> components there. This file sits in the `CoordinateMetric` hierarchy, alongside
> `CoordinateMetric/Ricci.lean` and `CoordinateMetric/RicciScalar.lean`, and records the components as
> an `EinsteinTensor`, the symmetric all-covariant form used across the library.

## ii. Key results

> - `CoordinateMetric.einsteinComp` : Einstein components `G_{σν} = Ric_{σν} - (1/2) R g_{σν}` of a
>   coordinate metric.
> - `CoordinateMetric.einsteinComp_eq_einsteinOfRiemannComp` : the components as the trace reversal
>   `Ric_{σν} - (1/2) R g_{σν}` of the packaged `RiemannTensor`.
> - `CoordinateMetric.einsteinComp_symm` : symmetry `G_{σν} = G_{νσ}` of the Einstein components.
> - `CoordinateMetric.einsteinTensor` : the Einstein tensor packaged as an `EinsteinTensor`, with
>   `CoordinateMetric.einsteinTensor_comp` identifying its components with `einsteinComp`.
> - `CoordinateMetric.einsteinTensor_def`, `CoordinateMetric.einsteinTensor_tensor` : the packaged
>   tensor read through `einsteinTensorOfRiemann` and its underlying tensor.
> - `CoordinateMetric.einsteinComp_const` : vanishing Einstein components for a locally constant
>   metric.
> - `CoordinateMetric.einsteinComp_null_contraction` : for a `g`-null vector `k`, the Einstein
>   quadratic form agrees with the Ricci quadratic form, `G(k,k) = Ric(k,k)`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8, Sec. 8.5 &
>   Ch. 13, Sec. 13.5. [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 4, The Field Equations
>   (https://arxiv.org/pdf/gr-qc/9712019#page=110). [ref: Carroll1997]

## A. Einstein tensor of a metric

> Every result below concerns this difference, so it needs no curvature data beyond `ricciComp` and
> `ricciScalar` of the same coordinate metric.

**`GeneralRelativity.CoordinateMetric.einsteinComp`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L77).

> Covariant components of the Einstein tensor of a metric on `SpaceTime d`:
> `G_{σν} = Ric_{σν} - (1/2) R g_{σν}`, the trace reversal of the Ricci tensor.

```lean
noncomputable def einsteinComp {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_def`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L83).

> The Einstein components as the trace-reversed Ricci components
> `G_{σν} = Ric_{σν} - (1/2) R g_{σν}`.

```lean
lemma einsteinComp_def {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (σ ν : Fin 1 ⊕ Fin d) :
    C.einsteinComp x σ ν = C.ricciComp x σ ν - (1 / 2) * C.ricciScalar x * C.gComp x σ ν
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_eq_einsteinOfRiemannComp`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L90).

> The Einstein components are the trace reversal `Ric_{σν} - (1/2) R g_{σν}` of the packaged
> Riemann tensor, with the same inverse metric:
> `G_{σν} = ricciOfRiemannComp g^{·} R - (1/2) R g_{σν}`.

```lean
lemma einsteinComp_eq_einsteinOfRiemannComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    C.einsteinComp x σ ν =
      einsteinOfRiemannComp (C.gComp x) (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2) σ ν
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_symm`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L101).

> Symmetry of the Einstein components: `G_{σν} = G_{νσ}`. Symmetry of the Ricci components and
> of the metric are the two inputs.

```lean
lemma einsteinComp_symm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    C.einsteinComp x σ ν = C.einsteinComp x ν σ
```

**`GeneralRelativity.CoordinateMetric.einsteinTensor`**, a def, [line 109](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L109).

> The Einstein tensor of a regular `C²` coordinate metric, packaged as an `EinsteinTensor` so
> that the abstract Einstein API applies to it.

```lean
noncomputable def einsteinTensor {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) : EinsteinTensor d
```

**`GeneralRelativity.CoordinateMetric.einsteinTensor_def`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L117).

> The packaged coordinate Einstein tensor is `einsteinTensorOfRiemann` applied to the metric, its
> inverse and its packaged Riemann tensor.

```lean
lemma einsteinTensor_def {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.einsteinTensor hdom hgC2 =
      einsteinTensorOfRiemann (C.gComp x) (C.ginvComp x) (C.gComp_symm x)
        (C.ginvComp_symm (mem_of_mem_nhds hdom)) (C.toRiemannTensorOfC2 hdom hgC2)
```

**`GeneralRelativity.CoordinateMetric.einsteinTensor_tensor`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L126).

> The underlying tensor of the packaged coordinate Einstein tensor is the trace reversal of the
> inverse metric with the packaged Riemann tensor.

```lean
lemma einsteinTensor_tensor {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    (C.einsteinTensor hdom hgC2).tensor =
      einsteinTensorOfRiemannTensor (C.gComp x) (C.ginvComp x)
        (C.toRiemannTensorOfC2 hdom hgC2)
```

**`GeneralRelativity.CoordinateMetric.einsteinTensor_comp`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L134).

> The components of the packaged coordinate Einstein tensor are `einsteinComp`.

```lean
lemma einsteinTensor_comp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    (C.einsteinTensor hdom hgC2).comp σ ν = C.einsteinComp x σ ν
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_const`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L143).

> If the metric is constant in a neighborhood of a spacetime point, its Einstein components
> vanish there.

```lean
lemma einsteinComp_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (σ ν : Fin 1 ⊕ Fin d) :
    C.einsteinComp x σ ν = 0
```

**`GeneralRelativity.CoordinateMetric.einsteinComp_null_contraction`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean#L152).

> Null contraction of the Einstein tensor: for a `g`-null vector `k` (i.e.
> `∑ σ ν, g_{σν} k^σ k^ν = 0`), the Einstein quadratic form agrees with the Ricci quadratic
> form, `∑ σ ν, k^σ k^ν G_{σν} = ∑ σ ν, k^σ k^ν Ric_{σν}`. This is the coordinate form of
> `G(k,k) = Ric(k,k)` used to pass from the weak energy condition to null convergence.

```lean
lemma einsteinComp_null_contraction {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (k : Fin 1 ⊕ Fin d → ℝ)
    (hnull : (∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.gComp x σ ν * k σ * k ν) = 0) :
    (∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        k σ * k ν * C.einsteinComp x σ ν) =
      (∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        k σ * k ν * C.ricciComp x σ ν)
```

## Depends on

- [Ricci scalar of a coordinate metric](coordinatemetric-ricciscalar.md)
- [Einstein tensor from the Riemann tensor](einstein-ofriemann.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Einstein.lean)
