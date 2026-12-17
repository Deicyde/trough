---
declaration: module
origin: cited
lean: GeneralRelativity.Modified.Nordstrom.NordstromSpacetime, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric_gComp, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric_ginvComp, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric_domain, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.light_deflection_zero, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.christoffel_eq, GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.ricciComp_diag
statement: formalized
proof: formalized
---

# Nordström scalar gravitation (Einstein–Fokker formulation)

The module `PhyslibAlpha.Relativity.Modified.Nordstrom.Basic`, [PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean): 10 declarations, 10 with a docstring.

> Nordström's theory as the conformally flat spacetime `φ² η`: coincident null cones, the conformal
> connection, and the four-dimensional identity `R = -6 □φ / φ³`.

## i. Overview

> Nordström's second scalar theory of gravity replaces the metric as the gravitational field by a
> single scalar `φ` on flat spacetime. Its geometric form, due to Einstein and Fokker, is the
> conformally flat metric `g = φ² η`: the light cone of `g` is that of `η` at every point, so the
> theory has no light bending, and the curvature of `g` is a second-order operator on `φ`.
>
> A `NordstromSpacetime` carries the scalar field, and its metric is the conformal rescaling of the
> Minkowski metric by `φ²`, restricted to the chart where `φ` does not vanish. The connection and the
> scalar curvature are then instances of the conformal formulas of `Metrics/Conformal/`, not new
> computations: `christoffel_eq` is the classical conformal connection written out for `η`, and
> `ricciScalar` is the Einstein–Fokker identity `R = -6 □φ / φ³`, in which the gradient term of the
> general conformal scalar curvature vanishes in four dimensions.

## ii. Key results

> - `NordstromSpacetime` : a scalar field `φ` whose spacetime metric is `φ² η`.
> - `NordstromSpacetime.metric` : the metric `φ² η` as a `CoordinateMetric 3`, with components
>   `φ² η_{μν}` (`metric_gComp`) and inverse components `φ⁻² η^{μν}` (`metric_ginvComp`).
> - `NordstromSpacetime.light_deflection_zero` : the null cone of `φ² η` is that of `η`, the reason
>   the theory predicts no bending of light.
> - `NordstromSpacetime.christoffel_eq` : the classical conformal connection of `φ² η`.
> - `NordstromSpacetime.ricciScalar` : the Einstein–Fokker identity `R = -6 □φ / φ³`.
> - `NordstromSpacetime.einsteinFokker_iff` : the geometric equation `R = 24 π T` is Nordström's
>   scalar wave equation `□φ = -4 π φ³ T`.

## iv. References

> * G. Nordström, *Zur Theorie der Gravitation vom Standpunkt des Relativitätsprinzips*, Annalen der
>   Physik 347, pp. 533-554 (1913). [ref: Nordstrom1913]
> * A. Einstein and A. D. Fokker, *Die Nordströmsche Gravitationstheorie vom Standpunkt des absoluten
>   Differentialkalküls*, Annalen der Physik 349, pp. 321-328 (1914). [ref: EinsteinFokker1914]
> * G. Nordström, *Relativitätsprinzip und Gravitation*, Physikalische Zeitschrift 13, pp. 1126-1129
>   (1912). [ref: Nordstrom1912]
> * J. D. Norton, *Einstein, Nordström and the Early Demise of Scalar, Lorentz-Covariant Theories of
>   Gravitation*, Archive for History of Exact Sciences 45, pp. 17-94 (1992), Sec. 2-4.
>   [ref: Norton1992]

## A. The conformally flat metric and its null cone

> The metric is the Minkowski metric multiplied by `φ²`, so its inverse is multiplied by `φ⁻²` and
> its null cone is the Minkowski one. A light ray therefore travels along the same direction in `φ² η`
> as in flat spacetime.

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime`**, a structure, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L91).

> A spacetime of Nordström's scalar theory of gravity, given by the scalar field `φ` whose metric
> is the conformally flat `g = φ² η`.

```lean
structure NordstromSpacetime where
  /-- The scalar field `φ` of the conformally flat metric `g = φ² η`. -/
  φ : SpaceTime 3 → ℝ
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric`**, a def, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L97).

> The metric `g = φ² η` of a Nordström spacetime, as a coordinate metric on the chart where the
> scalar field does not vanish.

```lean
noncomputable def NordstromSpacetime.metric (N : NordstromSpacetime) : CoordinateMetric 3
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric_gComp`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L102).

> The covariant components of the Nordström metric are those of the Minkowski metric multiplied
> by `φ²`.

```lean
lemma NordstromSpacetime.metric_gComp (N : NordstromSpacetime) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) :
    N.metric.gComp x μ ν = N.φ x ^ 2 * (minkowski 3).gComp x μ ν
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric_ginvComp`**, a lemma, [line 109](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L109).

> The contravariant components of the inverse Nordström metric are those of the inverse Minkowski
> metric multiplied by `φ⁻²`.

```lean
lemma NordstromSpacetime.metric_ginvComp (N : NordstromSpacetime) (x : SpaceTime 3)
    (μ ν : Fin 1 ⊕ Fin 3) :
    N.metric.ginvComp x μ ν = (N.φ x ^ 2)⁻¹ * (minkowski 3).ginvComp x μ ν
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.metric_domain`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L116).

> The metric of a Nordström spacetime is regular exactly where its scalar field does not
> vanish.

```lean
lemma NordstromSpacetime.metric_domain (N : NordstromSpacetime) :
    N.metric.domain = {x | N.φ x ≠ 0}
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.light_deflection_zero`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L123).

> Zero light deflection in Nordström's theory: the null directions of `φ² η` are those of `η`, so
> a light ray is not bent by the gravitational field.

```lean
lemma NordstromSpacetime.light_deflection_zero (N : NordstromSpacetime) (x : SpaceTime 3)
    (hφ : N.φ x ≠ 0) (v : SpaceTime 3) :
    IsNullVector N.metric x v ↔ IsNullVector (minkowski 3) x v
```

## B. The conformal connection

> The connection of `φ² η` is the classical conformal connection: the derivatives of `φ` with the
> indices shifted by the metric, with no contribution from the base connection, the Minkowski metric
> being constant.

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.christoffel_eq`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L141).

> The Christoffel symbols of the Nordström metric in closed form,
> `Γ^k_{ij} = δ^k_j ∂_i φ / φ + δ^k_i ∂_j φ / φ - η_{ij} η^{kl} ∂_l φ / φ`, which is the conformal
> connection of `φ² η` over the constant metric `η`.

```lean
lemma NordstromSpacetime.christoffel_eq (N : NordstromSpacetime) (x : SpaceTime 3)
    (hφ : N.φ x ≠ 0) (hφD : DifferentiableAt ℝ N.φ x) (k i j : Fin 1 ⊕ Fin 3) :
    N.metric.christoffel x k i j =
      (if k = j then ∂_ i N.φ x / N.φ x else 0) + (if k = i then ∂_ j N.φ x / N.φ x else 0)
        - (minkowski 3).gComp x i j *
            (∑ l : Fin 1 ⊕ Fin 3, (minkowski 3).ginvComp x k l * (∂_ l N.φ x / N.φ x))
```

## C. The scalar curvature and the Einstein–Fokker equation

> Contracting the conformal Ricci tensor of `φ² η` gives `R = -6 □φ / φ³`. Einstein and Fokker read
> the field equation off this scalar, and it is equivalent to Nordström's nonlinear wave equation for
> the scalar field.

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.ricciComp_diag`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L165).

> The diagonal Ricci components of a Nordström spacetime in closed form: the second derivative of
> the scalar field along the index, the square of its first derivative, and the d'Alembertian
> contracted against the metric.

```lean
lemma NordstromSpacetime.ricciComp_diag (N : NordstromSpacetime) (x : SpaceTime 3)
    (hφ : N.φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 N.φ x) (σ : Fin 1 ⊕ Fin 3) :
    N.metric.ricciComp x σ σ =
      (-(2 : ℝ) * (N.φ x * ∂_ σ (fun y => ∂_ σ N.φ y) x - 2 * ∂_ σ N.φ x * ∂_ σ N.φ x)
        - (minkowski 3).gComp x σ σ *
            (N.φ x * minkowskiDalembertian N.φ x
              + ∑ μ : Fin 1 ⊕ Fin 3, ∑ τ : Fin 1 ⊕ Fin 3,
                  (minkowski 3).ginvComp x μ τ * ∂_ μ N.φ x * ∂_ τ N.φ x))
        / N.φ x ^ 2
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.ricciScalar`**, a lemma, [line 178](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L178).

> The Einstein–Fokker identity for a Nordström spacetime: the scalar curvature of `φ² η` is
> `R = -6 □φ / φ³`, the four-dimensional conformal scalar curvature with its gradient term gone.

```lean
lemma NordstromSpacetime.ricciScalar (N : NordstromSpacetime) (x : SpaceTime 3)
    (hφ : N.φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 N.φ x) :
    N.metric.ricciScalar x = -6 * minkowskiDalembertian N.φ x / N.φ x ^ 3
```

**`GeneralRelativity.Modified.Nordstrom.NordstromSpacetime.einsteinFokker_iff`**, a lemma, [line 185](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean#L185).

> The field equation of Nordström's theory in its two forms: the geometric equation
> `R = 24 π T` is equivalent to the scalar wave equation `□φ = -4 π φ³ T`.

```lean
lemma NordstromSpacetime.einsteinFokker_iff (N : NordstromSpacetime) (x : SpaceTime 3)
    (hφ : N.φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 N.φ x) (T : ℝ) :
    N.metric.ricciScalar x = 24 * Real.pi * T ↔
      minkowskiDalembertian N.φ x = -4 * Real.pi * N.φ x ^ 3 * T
```

## Depends on

- [The Minkowski d'Alembertian of a scalar field](../general/part-01/coordinatemetric-minkowskidalembertian.md)
- [Ricci scalar of a coordinate metric](../general/part-01/coordinatemetric-ricciscalar.md)
- [Null vectors and conformal invariance](../general/part-02/metrics-conformal-nullvector.md)

## Proof depends on

- [Ricci curvature of a conformal rescaling](../general/part-02/metrics-conformal-ricci.md)

## Sources

- [PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/Modified/Nordstrom/Basic.lean)
