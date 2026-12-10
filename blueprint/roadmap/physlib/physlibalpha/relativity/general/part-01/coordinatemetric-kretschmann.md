---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.kretschmann, GeneralRelativity.CoordinateMetric.kretschmann_def, GeneralRelativity.CoordinateMetric.kretschmann_eq_kretschmannOfRiemann, GeneralRelativity.CoordinateMetric.kretschmann_const
statement: formalized
proof: formalized
---

# Kretschmann scalar of a coordinate metric

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Kretschmann`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean): 4 declarations, 4 with a docstring.

> The fully contracted square of the Riemann tensor of a spacetime coordinate metric field.

## i. Overview

> Contracting the covariant Riemann components of a metric with their fully raised copy gives the
> Kretschmann scalar `K = R_{ρσμν} R^{ρσμν}`, the curvature invariant that cannot be removed by a
> change of coordinates and that is used to detect curvature singularities. In coordinates the
> contraction is a sum over the inverse-metric components and the covariant curvature components, so
> it needs no derivatives beyond those already used for the Christoffel symbols. A metric that is
> constant in a neighbourhood of a point has vanishing Kretschmann scalar there. This file sits in
> the `CoordinateMetric` hierarchy, alongside `CoordinateMetric/RicciScalar.lean`, and states the
> invariant both through `covariantRiemannComp` and as the contraction of the packaged
> `RiemannTensor`.

## ii. Key results

> - `CoordinateMetric.kretschmann` : the Kretschmann scalar `K = ∑ ρ σ μ ν, R_{ρσμν} R^{ρσμν}` of a
>   coordinate metric.
> - `CoordinateMetric.kretschmann_def` : the scalar as the explicit contraction of
>   `covariantRiemannComp` with the inverse metric.
> - `CoordinateMetric.kretschmann_eq_kretschmannOfRiemann` : the scalar of the packaged
>   `RiemannTensor`, `kretschmannOfRiemann g^{·} R`.
> - `CoordinateMetric.kretschmann_const` : vanishing Kretschmann scalar for a locally constant metric.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]

## A. The Kretschmann scalar of a metric

> The contraction uses both `ginvComp` and `covariantRiemannComp` of the same coordinate metric.

**`GeneralRelativity.CoordinateMetric.kretschmann`**, a def, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean#L70).

> The Kretschmann scalar of a metric on `SpaceTime d`:
> `K = ∑ ρ σ μ ν, R_{ρσμν} R^{ρσμν}`, the fully contracted square of the covariant Riemann tensor
> against the inverse metric.

```lean
noncomputable def kretschmann {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.kretschmann_def`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean#L79).

> The Kretschmann scalar as the explicit contraction of `covariantRiemannComp` with the inverse
> metric.

```lean
lemma kretschmann_def {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    C.kretschmann x =
      ∑ ρ : Fin 1 ⊕ Fin d, ∑ σ : Fin 1 ⊕ Fin d, ∑ μ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.covariantRiemannComp x ρ σ μ ν *
          ∑ α : Fin 1 ⊕ Fin d, ∑ β : Fin 1 ⊕ Fin d, ∑ γ : Fin 1 ⊕ Fin d, ∑ δ : Fin 1 ⊕ Fin d,
            C.ginvComp x ρ α * C.ginvComp x σ β * C.ginvComp x μ γ * C.ginvComp x ν δ *
              C.covariantRiemannComp x α β γ δ
```

**`GeneralRelativity.CoordinateMetric.kretschmann_eq_kretschmannOfRiemann`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean#L90).

> The Kretschmann scalar of a coordinate metric is the Kretschmann scalar of its curvature read as
> a `RiemannTensor`, with the same inverse metric:
> `K = kretschmannOfRiemann g^{·} R`.

```lean
lemma kretschmann_eq_kretschmannOfRiemann {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.kretschmann x =
      kretschmannOfRiemann (C.ginvComp x) (C.toRiemannTensorOfC2 hdom hgC2)
```

**`GeneralRelativity.CoordinateMetric.kretschmann_const`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean#L104).

> If the metric is constant in a neighbourhood of a spacetime point, its Kretschmann scalar
> vanishes there.

```lean
lemma kretschmann_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) : C.kretschmann x = 0
```

## Depends on

- [Covariant Riemann tensor of a coordinate metric](coordinatemetric-toriemanntensor.md)
- [Kretschmann scalar](../part-02/riemann-kretschmann.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Kretschmann.lean)
