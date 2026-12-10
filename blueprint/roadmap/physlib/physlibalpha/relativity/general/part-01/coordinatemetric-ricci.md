---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.ricciComp, GeneralRelativity.CoordinateMetric.ricciComp_def, GeneralRelativity.CoordinateMetric.ricciComp_eq_ricciOfRiemannComp, GeneralRelativity.CoordinateMetric.ricciComp_symm, GeneralRelativity.CoordinateMetric.ricciTensor, GeneralRelativity.CoordinateMetric.ricciTensor_def, GeneralRelativity.CoordinateMetric.ricciTensor_tensor, GeneralRelativity.CoordinateMetric.ricciTensor_comp_eq_ricciOfRiemannComp
statement: formalized
proof: formalized
---

# Ricci curvature of a coordinate metric

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Ricci`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean): 13 declarations, 13 with a docstring.

> Components of the Ricci tensor of a spacetime coordinate metric field.

## i. Overview

> Tracing the mixed-index Riemann tensor of a metric, `Ric_{σν} = R^ρ_{σρν}`, gives the Ricci tensor
> of that metric. In coordinates the trace is a sum of mixed-index Riemann components over the
> contracted index, so the components are expressed through the same Christoffel symbols and their
> derivatives, and evaluating them never requires re-differentiating the metric. The trace form makes
> the flat case immediate: a metric that is constant in a neighbourhood of a point has vanishing
> Ricci components there. This file sits in the `CoordinateMetric` hierarchy, alongside
> `CoordinateMetric/Riemann.lean`, and records the components as a `RicciTensor`, the symmetric
> all-covariant form used across the library.

## ii. Key results

> - `CoordinateMetric.ricciComp` : mixed-index Ricci components `Ric_{σν} = ∑ ρ, R^ρ_{σρν}` of a
>   coordinate metric.
> - `CoordinateMetric.ricciComp_formula` : the same components written out in Christoffel symbols.
> - `CoordinateMetric.ricciComp_eq_sum_basis_repr` : the components as the trace of
>   `CoordinateMetric.riemann`.
> - `CoordinateMetric.ricciComp_eq_ricciOfRiemannComp` : the components as the contraction
>   `∑ k l, g^{kl} R_{kσlν}` of the packaged `RiemannTensor`.
> - `CoordinateMetric.ricciComp_symm` : symmetry `Ric_{σν} = Ric_{νσ}` of the Ricci components.
> - `CoordinateMetric.ricciTensor` : the Ricci tensor packaged as a `RicciTensor`, with
>   `CoordinateMetric.ricciTensor_comp` identifying its components with `ricciComp`.
> - `CoordinateMetric.ricciTensor_def`, `CoordinateMetric.ricciTensor_tensor` and
>   `CoordinateMetric.ricciTensor_comp_eq_ricciOfRiemannComp` : the packaged tensor read through
>   `ricciTensorOfRiemann`, its underlying tensor, and its components in both directions.
> - `CoordinateMetric.ricciComp_const` : vanishing Ricci components for a locally constant metric.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8, Sec. 8.5 &
>   Ch. 13, Sec. 13.5. [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=83). [ref: Carroll1997]

## A. Ricci curvature of a metric

> Every result below concerns this trace, so it needs no curvature data beyond
> `CoordinateMetric.riemannComp`.

**`GeneralRelativity.CoordinateMetric.ricciComp`**, a def, [line 81](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L81).

> Mixed-index components of the Ricci curvature tensor of a metric on `SpaceTime d`:
> `Ric_{σν} = ∑ ρ, R^ρ_{σρν}`.

```lean
noncomputable def ricciComp {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.ricciComp_def`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L86).

> The Ricci components as the trace `∑ ρ, R^ρ_{σρν}` of the mixed-index Riemann components.

```lean
lemma ricciComp_def {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) :
    C.ricciComp x σ ν = ∑ ρ, C.riemannComp x ρ σ ρ ν
```

**`GeneralRelativity.CoordinateMetric.ricciComp_eq_ricciOfRiemannComp`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L92).

> The Ricci components are the contraction of the covariant curvature against the inverse metric:
> `Ric_{σν} = ∑ k l, g^{kl} R_{kσlν}`. This is the metric-compatibility identity applied inside the
> trace.

```lean
lemma ricciComp_eq_ricciOfRiemannComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    C.ricciComp x σ ν =
      ricciOfRiemannComp (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2) σ ν
```

**`GeneralRelativity.CoordinateMetric.ricciComp_symm`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L108).

> Symmetry of the Ricci components: `Ric_{σν} = Ric_{νσ}`. Pair symmetry of the covariant
> curvature and symmetry of the inverse metric are the two inputs.

```lean
lemma ricciComp_symm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    C.ricciComp x σ ν = C.ricciComp x ν σ
```

**`GeneralRelativity.CoordinateMetric.ricciTensor`**, a def, [line 119](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L119).

> The Ricci tensor of a regular `C²` coordinate metric, packaged as a `RicciTensor` so that the
> abstract Ricci API applies to it.

```lean
noncomputable def ricciTensor {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) : RicciTensor d
```

**`GeneralRelativity.CoordinateMetric.ricciTensor_def`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L127).

> The packaged coordinate Ricci tensor is `ricciTensorOfRiemann` applied to the metric's inverse
> and its packaged Riemann tensor.

```lean
lemma ricciTensor_def {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.ricciTensor hdom hgC2 =
      ricciTensorOfRiemann (C.ginvComp x) (C.ginvComp_symm (mem_of_mem_nhds hdom))
        (C.toRiemannTensorOfC2 hdom hgC2)
```

**`GeneralRelativity.CoordinateMetric.ricciTensor_tensor`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L136).

> The underlying tensor of the packaged coordinate Ricci tensor is the contraction of the inverse
> metric with the packaged Riemann tensor.

```lean
lemma ricciTensor_tensor {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    (C.ricciTensor hdom hgC2).tensor =
      ricciTensorOfRiemannTensor (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2)
```

**`GeneralRelativity.CoordinateMetric.ricciTensor_comp_eq_ricciOfRiemannComp`**, a lemma, [line 144](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L144).

> The components of the packaged coordinate Ricci tensor are the contraction
> `∑ k l, g^{kl} R_{kσlν}` of the inverse metric with the packaged Riemann tensor.

```lean
lemma ricciTensor_comp_eq_ricciOfRiemannComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    (C.ricciTensor hdom hgC2).comp σ ν =
      ricciOfRiemannComp (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2) σ ν
```

**`GeneralRelativity.CoordinateMetric.ricciOfRiemannComp_eq_ricciTensor_comp`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L153).

> Conversely, the contraction `∑ k l, g^{kl} R_{kσlν}` of the metric data is the corresponding
> component of the packaged coordinate Ricci tensor.

```lean
lemma ricciOfRiemannComp_eq_ricciTensor_comp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    ricciOfRiemannComp (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2) σ ν =
      (C.ricciTensor hdom hgC2).comp σ ν
```

**`GeneralRelativity.CoordinateMetric.ricciTensor_comp`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L161).

> The components of the packaged coordinate Ricci tensor are `ricciComp`.

```lean
lemma ricciTensor_comp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (σ ν : Fin 1 ⊕ Fin d) :
    (C.ricciTensor hdom hgC2).comp σ ν = C.ricciComp x σ ν
```

**`GeneralRelativity.CoordinateMetric.ricciComp_eq_sum_basis_repr`**, a lemma, [line 169](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L169).

> The Ricci components in the standard basis are the trace of the Riemann tensor over `ρ`.

```lean
lemma ricciComp_eq_sum_basis_repr {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (σ ν : Fin 1 ⊕ Fin d) :
    C.ricciComp x σ ν =
      ∑ ρ, (Tensor.basis _).repr (C.riemann x) ![ρ, σ, ρ, ν]
```

### A.1. Explicit Christoffel formula

> Writing out `riemannComp` in the trace turns the Ricci components into a sum of Christoffel symbols
> and their coordinate derivatives.

**`GeneralRelativity.CoordinateMetric.ricciComp_formula`**, a lemma, [line 186](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L186).

> Explicit Christoffel formula for the Ricci components:
> `Ric_{σν} = ∑ ρ, (∂_ρ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{ρσ} + ∑ l, (Γ^ρ_{ρl} Γ^l_{νσ} - Γ^ρ_{νl} Γ^l_{ρσ}))`.

```lean
lemma ricciComp_formula {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (σ ν : Fin 1 ⊕ Fin d) :
    C.ricciComp x σ ν =
      ∑ ρ, (∂_ ρ (fun y => C.christoffel y ρ ν σ) x
        - ∂_ ν (fun y => C.christoffel y ρ ρ σ) x
        + ∑ l, (C.christoffel x ρ ρ l * C.christoffel x l ν σ
              - C.christoffel x ρ ν l * C.christoffel x l ρ σ))
```

### A.2. Locally constant metrics

> A metric that is constant in a neighbourhood of a point has vanishing Riemann components there, so
> its Ricci components vanish as well.

**`GeneralRelativity.CoordinateMetric.ricciComp_const`**, a lemma, [line 206](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean#L206).

> If the metric is constant in a neighborhood of a spacetime point, its Ricci components vanish
> there.

```lean
lemma ricciComp_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (σ ν : Fin 1 ⊕ Fin d) :
    C.ricciComp x σ ν = 0
```

## Depends on

- [Covariant Riemann tensor of a coordinate metric](coordinatemetric-toriemanntensor.md)
- [Ricci tensor from the Riemann tensor](../part-02/ricci-ofriemann.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Ricci.lean)
