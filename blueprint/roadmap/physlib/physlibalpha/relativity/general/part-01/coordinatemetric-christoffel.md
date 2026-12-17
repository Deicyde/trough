---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.christoffel, GeneralRelativity.CoordinateMetric.christoffel_formula, GeneralRelativity.CoordinateMetric.christoffel_symm, GeneralRelativity.CoordinateMetric.christoffel_diag, GeneralRelativity.CoordinateMetric.christoffel_differentiableAt, GeneralRelativity.CoordinateMetric.christoffel_congr_nhds, GeneralRelativity.CoordinateMetric.christoffel_const, GeneralRelativity.CoordinateMetric.christoffel_eventuallyEq_zero_of_const
statement: formalized
proof: formalized
---

# Coordinate Christoffel symbols

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Christoffel`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean): 15 declarations, 15 with a docstring; 3 private, not shown.

> Levi-Civita Christoffel symbols of a spacetime coordinate metric field and metric compatibility.

## i. Overview

> On a curved coordinate chart on `SpaceTime d`, parallel transport and the geodesic equation are
> governed by the Levi-Civita Christoffel symbols
> `Γ^k_{ij} = (1/2) g^{kl} (∂_i g_{jl} + ∂_j g_{il} - ∂_l g_{ij})`. Symmetry of the metric
> guarantees torsion-free symmetry `Γ^k_{ij} = Γ^k_{ji}`, and for a diagonal inverse metric the
> contraction sum reduces to a single term. In locally flat coordinates where the metric is constant
> in a neighborhood, all connection coefficients vanish identically. Everywhere on the regular
> domain, the Levi-Civita connection satisfies metric compatibility `∇_l g_{kj} = 0`; differentiating
> this relation once more yields the second partial derivative expansion `∂_p ∂_q g_{ασ}` used to
> establish first-pair antisymmetry of the covariant Riemann curvature tensor.

## ii. Key results

> - `CoordinateMetric.christoffel` : Levi-Civita Christoffel symbols `Γ^k_{ij}` of a coordinate
>   metric on `SpaceTime d`.
> - `CoordinateMetric.christoffel_symm` : torsion-free symmetry `Γ^k_{ij} = Γ^k_{ji}`.
> - `CoordinateMetric.metric_compatibility` : metric compatibility `∇_l g_{kj} = 0` on the regular
>   domain.
> - `CoordinateMetric.sum_ginvComp_mul_deriv_gComp` : the trace identity
>   `∑_{μν} g^{μν} ∂_ρ g_{μν} = 2 ∑_a Γ^a_{ρa}`, the coordinate form of
>   `∂_ρ log |det g| = 2 Γ^ν_{ρν}`.
> - `CoordinateMetric.sum_ginvComp_mul_christoffel` : the contraction
>   `∑_{σν} g^{σν} Γ^a_{σν} = -∑_σ ∂_σ g^{aσ} - ∑_{λb} g^{aλ} Γ^b_{λb}` of the connection against
>   the inverse metric, the divergence of the inverse metric corrected by the connection trace.
> - `CoordinateMetric.christoffel_const` : vanishing symbols at a locally constant metric point.
> - `CoordinateMetric.christoffel_differentiableAt` : differentiability of `Γ^k_{ij}` for a `C²`
>   metric in the interior of its regular domain.
> - `CoordinateMetric.deriv_deriv_g` : second spacetime partial derivatives of a regular `C²` metric
>   in terms of Christoffel derivatives and quadratic connection products.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.1. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8, Sec. 8.5.
>   [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   The Levi-Civita Connection. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Christoffel Connection
>   (https://arxiv.org/pdf/gr-qc/9712019#page=66). [ref: Carroll1997]

## A. Christoffel symbols from a coordinate metric

> At any spacetime point, contracting the inverse metric `g^{kl}` against the spacetime partial
> derivatives `∂_μ g_{ij}` yields the Levi-Civita connection coefficients.

**`GeneralRelativity.CoordinateMetric.christoffel`**, a def, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L83).

> Levi-Civita Christoffel symbols of the second kind for a coordinate metric on `SpaceTime d`:
> `Γ^k_{ij} = (1/2) g^{kl} (∂_i g_{jl} + ∂_j g_{il} - ∂_l g_{ij})`.

```lean
noncomputable def christoffel {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (k i j : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.christoffel_formula`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L91).

> Explicit formula for the Christoffel symbols of a coordinate metric:
> `Γ^k_{ij} = (1/2) g^{kl} (∂_i g_{jl} + ∂_j g_{il} - ∂_l g_{ij})`.

```lean
lemma christoffel_formula {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (k i j : Fin 1 ⊕ Fin d) :
    C.christoffel x k i j =
      (1 / 2) * ∑ l, C.ginvComp x k l *
        (∂_ i (fun y => C.gComp y j l) x + ∂_ j (fun y => C.gComp y i l) x
          - ∂_ l (fun y => C.gComp y i j) x)
```

**`GeneralRelativity.CoordinateMetric.christoffel_symm`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L101).

> Symmetry of the Christoffel symbols in the lower indices (`Γ^k_{ij} = Γ^k_{ji}`), following
> from metric symmetry `g_{ij} = g_{ji}`.

```lean
lemma christoffel_symm {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (k i j : Fin 1 ⊕ Fin d) :
    C.christoffel x k i j = C.christoffel x k j i
```

**`GeneralRelativity.CoordinateMetric.christoffel_diag`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L114).

> When the `k`-th row of the inverse metric has only a diagonal entry at a spacetime point,
> the contraction sum reduces to the single term `l = k`.

```lean
lemma christoffel_diag {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (k i j : Fin 1 ⊕ Fin d) (hdiag : ∀ l : Fin 1 ⊕ Fin d, l ≠ k → C.ginvComp x k l = 0) :
    C.christoffel x k i j =
      (1 / 2) * (C.ginvComp x k k *
        (∂_ i (fun y => C.gComp y j k) x + ∂_ j (fun y => C.gComp y i k) x
          - ∂_ k (fun y => C.gComp y i j) x))
```

**`GeneralRelativity.CoordinateMetric.christoffel_differentiableAt`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L125).

> The Christoffel symbols of a `C²` coordinate metric are differentiable at every interior point
> of its regular domain.

```lean
lemma christoffel_differentiableAt {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (k i j : Fin 1 ⊕ Fin d) :
    DifferentiableAt ℝ (fun y => C.christoffel y k i j) x
```

**`GeneralRelativity.CoordinateMetric.christoffel_congr_nhds`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L141).

> Christoffel symbols at a spacetime point depend only on the covariant metric in a neighborhood
> of that point and the inverse metric there.

```lean
lemma christoffel_congr_nhds {d : ℕ} {C₁ C₂ : CoordinateMetric d} (x : SpaceTime d)
    (k i j : Fin 1 ⊕ Fin d) (hg : ∀ᶠ y in nhds x, C₁.g y = C₂.g y)
    (hginv : C₁.ginv x = C₂.ginv x) :
    C₁.christoffel x k i j = C₂.christoffel x k i j
```

**`GeneralRelativity.CoordinateMetric.christoffel_const`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L159).

> If the metric is constant in a neighborhood of a spacetime point, its Christoffel symbols
> vanish there.

```lean
lemma christoffel_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (k i j : Fin 1 ⊕ Fin d) :
    C.christoffel x k i j = 0
```

**`GeneralRelativity.CoordinateMetric.christoffel_eventuallyEq_zero_of_const`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L174).

> If the metric is constant in a neighborhood of a spacetime point, its Christoffel symbols
> vanish identically in a neighborhood of that point.

```lean
lemma christoffel_eventuallyEq_zero_of_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (k i j : Fin 1 ⊕ Fin d) :
    (fun y => C.christoffel y k i j) =ᶠ[nhds x] fun _ => 0
```

**`GeneralRelativity.CoordinateMetric.sum_christoffel_mul_g`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L182).

> Contraction of a Christoffel symbol with the covariant metric on the regular domain:
> `∑ a, Γ^a_{lp} g_{aq} = (1/2) (∂_l g_{pq} + ∂_p g_{lq} - ∂_q g_{lp})`.

```lean
lemma sum_christoffel_mul_g {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (l p q : Fin 1 ⊕ Fin d) :
    (∑ a, C.christoffel x a l p * C.gComp x a q) =
      (1 / 2) * (∂_ l (fun y => C.gComp y p q) x +
        ∂_ p (fun y => C.gComp y l q) x - ∂_ q (fun y => C.gComp y l p) x)
```

**`GeneralRelativity.CoordinateMetric.metric_compatibility`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L205).

> Metric compatibility (`∇_l g_{kj} = 0`) in component form on the regular domain:
> `∂_l g_{kj} = ∑ a, Γ^a_{lk} g_{aj} + ∑ a, Γ^a_{lj} g_{ka}`.

```lean
lemma metric_compatibility {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain)
    (l k j : Fin 1 ⊕ Fin d) :
    ∂_ l (fun y => C.gComp y k j) x =
      (∑ a, C.christoffel x a l k * C.gComp x a j) +
        ∑ a, C.christoffel x a l j * C.gComp x k a
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_deriv_gComp`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L223).

> Trace of the metric derivative: on the regular domain,
> `∑_{μν} g^{μν} ∂_ρ g_{μν} = 2 ∑_a Γ^a_{ρa}`, the coordinate expression of
> `∂_ρ log |det g| = 2 Γ^ν_{ρν}`.

```lean
lemma sum_ginvComp_mul_deriv_gComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (ρ : Fin 1 ⊕ Fin d) :
    (∑ μ, ∑ ν, C.ginvComp x μ ν * ∂_ ρ (fun y => C.gComp y μ ν) x) =
      2 * (∑ a, C.christoffel x a ρ a)
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_christoffel`**, a lemma, [line 306](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L306).

> Contraction of the Christoffel symbols against the inverse metric on the regular domain:
> `∑_{σν} g^{σν} Γ^a_{σν} = -∑_σ ∂_σ g^{aσ} - ∑_{λb} g^{aλ} Γ^b_{λb}`, the divergence of the
> inverse metric corrected by the trace of the connection.

```lean
lemma sum_ginvComp_mul_christoffel {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x) (a : Fin 1 ⊕ Fin d) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * C.christoffel x a σ ν) =
      -(∑ σ, ∂_ σ (fun y => C.ginvComp y a σ) x)
        - ∑ l, ∑ b, C.ginvComp x a l * C.christoffel x b l b
```

**`GeneralRelativity.CoordinateMetric.metric_compatibility_nhds`**, a lemma, [line 344](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L344).

> Metric compatibility holds in a neighborhood of any interior point of the regular domain.

```lean
lemma metric_compatibility_nhds {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x) (a b c : Fin 1 ⊕ Fin d) :
    (fun y => ∂_ c (fun z => C.gComp z a b) y) =ᶠ[nhds x]
      fun y => (∑ β, C.christoffel y β c a * C.gComp y β b) +
        ∑ β, C.christoffel y β c b * C.gComp y a β
```

**`GeneralRelativity.CoordinateMetric.deriv_christoffel_mul_g`**, a lemma, [line 353](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L353).

> Spacetime partial derivative of a Christoffel-metric product `Γ^β_{qa} g_{bc}` expanded
> via metric compatibility at an interior point of the regular domain.

```lean
lemma deriv_christoffel_mul_g {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x)
    (β a b c p q : Fin 1 ⊕ Fin d) :
    ∂_ p (fun y => C.christoffel y β q a * C.gComp y b c) x =
      ∂_ p (fun y => C.christoffel y β q a) x * C.gComp x b c +
        C.christoffel x β q a * ((∑ γ, C.christoffel x γ p b * C.gComp x γ c) +
          ∑ γ, C.christoffel x γ p c * C.gComp x b γ)
```

**`GeneralRelativity.CoordinateMetric.deriv_deriv_g`**, a lemma, [line 369](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean#L369).

> Second spacetime partial derivative of a regular `C²` metric expanded via metric
> compatibility in terms of Christoffel derivatives and quadratic Christoffel products; subtracting
> the swapped indices `(p, q)` isolates the symmetric part of the covariant Riemann tensor.

```lean
lemma deriv_deriv_g {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x)
    (α σ p q : Fin 1 ⊕ Fin d) :
    ∂_ p (∂_ q (fun z => C.gComp z α σ)) x =
      (∑ β, ∂_ p (fun y => C.christoffel y β q α) x * C.gComp x β σ)
        + (∑ β, ∂_ p (fun y => C.christoffel y β q σ) x * C.gComp x α β)
        + (∑ β, ∑ γ, C.christoffel x β q α * C.christoffel x γ p β * C.gComp x γ σ)
        + (∑ β, ∑ γ, C.christoffel x β q α * C.christoffel x γ p σ * C.gComp x β γ)
        + (∑ β, ∑ γ, C.christoffel x β q σ * C.christoffel x γ p α * C.gComp x γ β)
        + (∑ β, ∑ γ, C.christoffel x β q σ * C.christoffel x γ p β * C.gComp x α γ)
```

## Depends on

- [Coordinate metric fields](coordinatemetric-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Christoffel.lean)
