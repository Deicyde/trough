---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.covariantRiemann, GeneralRelativity.CoordinateMetric.covariantRiemannComp, GeneralRelativity.CoordinateMetric.covariantRiemannComp_formula, GeneralRelativity.CoordinateMetric.covariantRiemannComp_eq_gComp_mul_of_diagonal, GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_covariantRiemannComp_of_diagonal, GeneralRelativity.CoordinateMetric.riemannComp_eq_sum_ginvComp_covariantRiemannComp, GeneralRelativity.CoordinateMetric.covariantRiemann_basis_repr_apply, GeneralRelativity.CoordinateMetric.covariantRiemannComp_skew_last
statement: formalized
proof: formalized
---

# Covariant coordinate Riemann curvature

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.CovariantRiemann`, [PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean): 18 declarations, 18 with a docstring; 2 private, not shown.

> Lowering the first index of the coordinate Riemann tensor with the metric and deriving its full
> covariant symmetry relations from metric regularity.

## i. Overview

> Curvature is most useful with all four indices down: the metric lowers the mixed components
> `R^α_{σμν}` to the covariant `R_{ρσμν} = g_{ρα} R^α_{σμν}`, the form that enters geodesic
> deviation, gravitational wave equations and the algebraic classification of spacetimes. The
> covariant tensor automatically inherits antisymmetry in the last index pair and the first
> (algebraic) Bianchi identity. For a `C²` metric evaluated in the interior of
> the regular domain, Schwarz mixed-derivative symmetry of `∂_μ ∂_ν g_{ασ}` yields first-pair
> antisymmetry `R_{ρσμν} = -R_{σρμν}`, and the cyclic Bianchi identity then implies pair-exchange
> symmetry `R_{ρσμν} = R_{μνρσ}`. For a locally constant metric, the covariant curvature tensor
> vanishes identically.

## ii. Key results

> - `CoordinateMetric.covariantRiemann` : covariant `(0, 4)` coordinate Riemann tensor obtained by
>   contracting `g_{ρα}` with `R^α_{σμν}`.
> - `CoordinateMetric.covariantRiemann_skew_first`, `CoordinateMetric.covariantRiemann_pair_symm` :
>   first-pair antisymmetry and pair-exchange symmetry for regular `C²` metrics.
> - `CoordinateMetric.covariantRiemannComp_eq_gComp_mul_of_diagonal`,
>   `CoordinateMetric.sum_ginvComp_mul_covariantRiemannComp_of_diagonal` : lowering and raising
>   collapse to the diagonal term for a diagonal metric.
> - `CoordinateMetric.riemannComp_eq_sum_ginvComp_covariantRiemannComp` : raising the first index
>   of the curvature with the inverse metric, `R^ρ_{σμν} = ∑ λ, g^{ρλ} R_{λσμν}`.
> - `CoordinateMetric.covariantRiemann_first_bianchi` : first (algebraic) Bianchi identity.
> - `CoordinateMetric.covariantRiemann_const` : vanishing covariant curvature tensor for a locally
>   constant metric.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13, Sec. 13.5.
>   [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Curvature. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. Covariant coordinate Riemann curvature

> Contracting the mixed curvature tensor `R^α_{σμν}` against `g_{ρα}` produces the covariant
> `(0, 4)` curvature tensor `R_{ρσμν}`, directly inheriting last-pair antisymmetry and the first
> Bianchi identity.

**`GeneralRelativity.CoordinateMetric.covariantRiemann`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L82).

> Covariant `(0, 4)` coordinate Riemann curvature tensor obtained by lowering the first index
> with the metric: `R_{ρσμν} = g_{ρα} R^α_{σμν}`.

```lean
noncomputable def covariantRiemann {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    ℝT[d, .down, .down, .down, .down]
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L88).

> Standard-basis component formula for the covariant coordinate Riemann curvature:
> `R_{ρσμν} = ∑ a, g_{ρa} R^a_{σμν}`.

```lean
noncomputable def covariantRiemannComp {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_formula`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L93).

> Explicit contraction formula for `covariantRiemannComp`.

```lean
lemma covariantRiemannComp_formula {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x ρ σ μ ν = ∑ a, C.gComp x ρ a * C.riemannComp x a σ μ ν
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_eq_gComp_mul_of_diagonal`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L100).

> For a diagonal metric the lowering sum keeps only its own index, so the covariant
> component is `g_{ρρ} R^ρ_{σμν}`.

```lean
lemma covariantRiemannComp_eq_gComp_mul_of_diagonal {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d)
    (hdiag : ∀ i j, i ≠ j → C.gComp x i j = 0) :
    C.covariantRiemannComp x ρ σ μ ν = C.gComp x ρ ρ * C.riemannComp x ρ σ μ ν
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_covariantRiemannComp_of_diagonal`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L112).

> Contracting the covariant components against four inverse-metric slots of a diagonal
> metric keeps only the diagonal term.

```lean
lemma sum_ginvComp_mul_covariantRiemannComp_of_diagonal {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (a b c e : Fin 1 ⊕ Fin d)
    (hdiag : ∀ i j, i ≠ j → C.ginvComp x i j = 0) :
    (∑ α : Fin 1 ⊕ Fin d, ∑ β : Fin 1 ⊕ Fin d, ∑ γ : Fin 1 ⊕ Fin d,
        ∑ δ : Fin 1 ⊕ Fin d,
          C.ginvComp x a α * C.ginvComp x b β * C.ginvComp x c γ * C.ginvComp x e δ *
            C.covariantRiemannComp x α β γ δ) =
      C.ginvComp x a a * C.ginvComp x b b * C.ginvComp x c c * C.ginvComp x e e *
        C.covariantRiemannComp x a b c e
```

**`GeneralRelativity.CoordinateMetric.riemannComp_eq_sum_ginvComp_covariantRiemannComp`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L148).

> Raising the first index of the covariant curvature with the inverse metric recovers the mixed
> components: `R^ρ_{σμν} = ∑ λ, g^{ρλ} R_{λσμν}`.

```lean
lemma riemannComp_eq_sum_ginvComp_covariantRiemannComp {d : ℕ} (C : CoordinateMetric d)
    {x : SpaceTime d} (hx : x ∈ C.domain) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.riemannComp x ρ σ μ ν =
      ∑ l, C.ginvComp x ρ l * C.covariantRiemannComp x l σ μ ν
```

**`GeneralRelativity.CoordinateMetric.covariantRiemann_basis_repr_apply`**, a lemma, [line 157](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L157).

> Standard-basis components of `covariantRiemann` equal `covariantRiemannComp`.

```lean
lemma covariantRiemann_basis_repr_apply {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.down, .down, .down, .down]) :
    (Tensor.basis _).repr (C.covariantRiemann x) b =
      C.covariantRiemannComp x (b 0) (b 1) (b 2) (b 3)
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_skew_last`**, a lemma, [line 169](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L169).

> Antisymmetry of the covariant coordinate Riemann components in the last index pair,
> `R_{ρσμν} = -R_{ρσνμ}`.

```lean
lemma covariantRiemannComp_skew_last {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x ρ σ μ ν = -C.covariantRiemannComp x ρ σ ν μ
```

**`GeneralRelativity.CoordinateMetric.covariantRiemann_skew_last`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L179).

> Antisymmetry of the covariant coordinate Riemann tensor in its last index pair,
> `R_{ρσμν} = -R_{ρσνμ}`.

```lean
lemma covariantRiemann_skew_last {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    {C.covariantRiemann x | ρ σ μ ν = -(C.covariantRiemann x | ρ σ ν μ)}ᵀ
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_first_bianchi`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L189).

> Algebraic first Bianchi identity for the covariant coordinate Riemann components,
> `R_{ασμν} + R_{αμνσ} + R_{ανσμ} = 0`.

```lean
lemma covariantRiemannComp_first_bianchi {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (α σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x α σ μ ν + C.covariantRiemannComp x α μ ν σ +
      C.covariantRiemannComp x α ν σ μ = 0
```

**`GeneralRelativity.CoordinateMetric.covariantRiemann_first_bianchi`**, a lemma, [line 201](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L201).

> Algebraic first Bianchi identity for the covariant coordinate Riemann tensor,
> `R_{ρσμν} + R_{ρμνσ} + R_{ρνσμ} = 0`.

```lean
lemma covariantRiemann_first_bianchi {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    {C.covariantRiemann x | ρ σ μ ν + C.covariantRiemann x | ρ μ ν σ +
      C.covariantRiemann x | ρ ν σ μ}ᵀ = 0
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_const`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L214).

> A locally constant metric has vanishing covariant curvature components.

```lean
lemma covariantRiemannComp_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x ρ σ μ ν = 0
```

**`GeneralRelativity.CoordinateMetric.covariantRiemann_const`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L221).

> A locally constant metric has vanishing covariant curvature tensor.

```lean
lemma covariantRiemann_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) :
    C.covariantRiemann x = 0
```

### A.1. First-pair antisymmetry and pair symmetry

> Differentiating the metric-compatibility relation once more expresses `∂_p ∂_q g_{ασ}` in terms of
> Christoffel derivatives and quadratic products; the symmetric quadratic cross-terms cancel in
> `∂_μ ∂_ν g_{ασ} - ∂_ν ∂_μ g_{ασ} = R_{ασμν} + R_{σαμν}`, so Schwarz symmetry yields first-pair
> antisymmetry and pair-exchange symmetry follows from the algebraic first Bianchi identity.

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_add_swap_eq_comm`**, a lemma, [line 259](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L259).

> The symmetric sum `R_{ασμν} + R_{σαμν}` equals the commutator
> `∂_μ ∂_ν g_{ασ} - ∂_ν ∂_μ g_{ασ}` of second spacetime partial derivatives of the metric.

```lean
lemma covariantRiemannComp_add_swap_eq_comm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x)
    (α σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x α σ μ ν + C.covariantRiemannComp x σ α μ ν =
      ∂_ μ (∂_ ν (fun z => C.gComp z α σ)) x -
        ∂_ ν (∂_ μ (fun z => C.gComp z α σ)) x
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_skew_first`**, a lemma, [line 288](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L288).

> Antisymmetry of the covariant coordinate Riemann components in their first index pair
> (`R_{ασμν} = -R_{σαμν}`), derived from Schwarz mixed-derivative symmetry on a `C²` metric field
> in the interior of the regular domain.

```lean
lemma covariantRiemannComp_skew_first {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x)
    (α σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x α σ μ ν = -C.covariantRiemannComp x σ α μ ν
```

**`GeneralRelativity.CoordinateMetric.covariantRiemann_skew_first`**, a lemma, [line 302](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L302).

> Antisymmetry of the covariant coordinate Riemann tensor in its first index pair,
> `R_{ρσμν} = -R_{σρμν}`, for a regular `C²` metric.

```lean
lemma covariantRiemann_skew_first {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    {C.covariantRiemann x | ρ σ μ ν = -(C.covariantRiemann x | σ ρ μ ν)}ᵀ
```

**`GeneralRelativity.CoordinateMetric.covariantRiemann_pair_symm`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L314).

> Pair-exchange symmetry `R_{ρσμν} = R_{μνρσ}` of the covariant coordinate Riemann tensor for a
> regular `C²` metric.

```lean
lemma covariantRiemann_pair_symm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    {C.covariantRiemann x | ρ σ μ ν = C.covariantRiemann x | μ ν ρ σ}ᵀ
```

**`GeneralRelativity.CoordinateMetric.covariantRiemannComp_pair_symm`**, a lemma, [line 325](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean#L325).

> Pair-exchange symmetry of the covariant curvature in components: `R_{ρσμν} = R_{μνρσ}` for a
> regular `C²` metric.

```lean
lemma covariantRiemannComp_pair_symm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.covariantRiemannComp x ρ σ μ ν = C.covariantRiemannComp x μ ν ρ σ
```

## Depends on

- [Coordinate Riemann curvature](coordinatemetric-riemann.md)

## Proof depends on

- [Covariant Riemann curvature tensor](../part-03/riemann-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/CovariantRiemann.lean)
