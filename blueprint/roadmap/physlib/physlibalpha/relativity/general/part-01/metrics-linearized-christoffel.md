---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.linearizedChristoffel, GeneralRelativity.Metrics.Linearized.linearizedChristoffel_symm, GeneralRelativity.Metrics.Linearized.differentiableAt_linearizedChristoffel
statement: formalized
proof: formalized
---

# Linearized Christoffel symbols

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.Christoffel`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean): 3 declarations, 3 with a docstring.

> The first-order connection of the metric `η_{μν} + h_{μν}`, as a function of the perturbation.

## i. Overview

> Expanding the Levi-Civita connection `Γ^ρ_{μν} = ½ g^{ρl} (∂_μ g_{νl} + ∂_ν g_{μl} - ∂_l g_{μν})`
> of `g_{μν} = η_{μν} + h_{μν}` to first order in `h`, the background contributes nothing (its
> connection vanishes, `CoordinateMetric.minkowski` being constant) and the inverse metric enters to
> zeroth order only, at its background value `η^{ρl}`. The first-order connection is therefore
>
> `Γ^{(1)ρ}_{μν} = ½ η^{ρl} (∂_μ h_{νl} + ∂_ν h_{μl} - ∂_l h_{μν})`,
>
> written here in the chart as `linearizedChristoffel`, with the partial derivatives `∂_` of
> `SpaceAndTime.SpaceTime.Derivatives` and the inverse background metric `η^{ρl}` read off the
> Minkowski coordinate metric.
>
> The perturbation enters only through its first derivatives, so the symbols are symmetric in their
> lower indices and differentiable wherever the components of `h` are twice differentiable.

## ii. Key results

> - `linearizedChristoffel` : the first-order connection `Γ^{(1)ρ}_{μν}`.
> - `linearizedChristoffel_symm` : symmetry `Γ^{(1)ρ}_{μν} = Γ^{(1)ρ}_{νμ}` in the lower indices.
> - `differentiableAt_linearizedChristoffel` : differentiability at a `C²` point.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18 (Sec. 18.1).
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. The linearized symbols

> The connection is contracted with the inverse of the flat background, which is constant, so the
> whole first-order dependence sits in the three partial derivatives of `h`.

**`GeneralRelativity.Metrics.Linearized.linearizedChristoffel`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean#L77).

> The first-order Christoffel symbols
> `Γ^{(1)ρ}_{μν} = ½ η^{ρl} (∂_μ h_{νl} + ∂_ν h_{μl} - ∂_l h_{μν})` of the metric
> `η_{μν} + h_{μν}`.

```lean
noncomputable def linearizedChristoffel (P : MetricPerturbation d) (x : SpaceTime d)
    (ρ μ ν : Fin 1 ⊕ Fin d) : ℝ
```

## B. Symmetry and regularity

> The symbols inherit the symmetry of `h` in the lower indices, and their differentiability follows
> from the components of `∂_ h` of a `C²` perturbation.

**`GeneralRelativity.Metrics.Linearized.linearizedChristoffel_symm`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean#L93).

> Symmetry of the linearized Christoffel symbols in their lower indices.

```lean
lemma linearizedChristoffel_symm (P : MetricPerturbation d) (x : SpaceTime d)
    (ρ μ ν : Fin 1 ⊕ Fin d) :
    linearizedChristoffel P x ρ μ ν = linearizedChristoffel P x ρ ν μ
```

**`GeneralRelativity.Metrics.Linearized.differentiableAt_linearizedChristoffel`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean#L104).

> A `C²` perturbation has differentiable linearized Christoffel symbols at the point.

```lean
lemma differentiableAt_linearizedChristoffel {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) (ρ μ ν : Fin 1 ⊕ Fin d) :
    DifferentiableAt ℝ (fun y => linearizedChristoffel P y ρ μ ν) x
```

## Depends on

- [Derivatives on SpaceTime](../../../../physlib/spaceandtime/spacetime/derivatives.md)
- [Coordinate metric fields](coordinatemetric-basic.md)
- [Linearized metric perturbations](metrics-linearized-basic.md)

## Proof depends on

- [Local spacetime partial derivatives](../../../spaceandtime/spacetime/derivatives.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Metrics/Linearized/Christoffel.lean)
