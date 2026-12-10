---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.riemannComp, GeneralRelativity.CoordinateMetric.riemann, GeneralRelativity.CoordinateMetric.riemannComp_formula, GeneralRelativity.CoordinateMetric.riemann_basis_repr_apply, GeneralRelativity.CoordinateMetric.riemann_eq_riemannOfConnection, GeneralRelativity.CoordinateMetric.riemannComp_skew_last, GeneralRelativity.CoordinateMetric.riemann_skew_last, GeneralRelativity.CoordinateMetric.riemannComp_first_bianchi
statement: formalized
proof: formalized
---

# Coordinate Riemann curvature

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Riemann`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean): 13 declarations, 13 with a docstring.

> Mixed-index `(1, 3)` Riemann curvature tensor of a spacetime coordinate metric field.

## i. Overview

> The Riemann tensor measures tidal deviation: nearby geodesics separate according to
> `[∇_μ, ∇_ν] V^ρ = R^ρ_{σμν} V^σ`. In that commutator convention, the coordinate Riemann
> curvature tensor of a metric field on `SpaceTime d` has mixed `(1, 3)` components
> `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} - Γ^ρ_{νλ} Γ^λ_{μσ}`.
> Antisymmetry in the last pair and the algebraic first Bianchi identity follow directly from the
> torsion-free Levi-Civita connection. Whenever closed-form connection expressions match the
> metric's Christoffel symbols locally, `CoordinateMetric.riemann` reduces to `riemannOfConnection`,
> and for a locally constant metric the curvature vanishes identically.

## ii. Key results

> - `CoordinateMetric.riemann` : mixed-index `(1, 3)` Riemann curvature tensor of a coordinate
>   metric, with components `R^ρ_{σμν}`.
> - `CoordinateMetric.riemann_eq_riemannOfConnection` : identification with `riemannOfConnection`
>   when the connection data agree locally.
> - `CoordinateMetric.riemann_skew_last` : antisymmetry in the last two curvature indices.
> - `CoordinateMetric.riemann_first_bianchi` : first (algebraic) Bianchi identity.
> - `CoordinateMetric.riemann_const` : vanishing curvature tensor for a locally constant metric.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8, Sec. 8.5 &
>   Ch. 13, Sec. 13.5. [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Curvature. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=83). [ref: Carroll1997]

## A. Coordinate Riemann curvature of a metric

> Differentiating the Levi-Civita Christoffel symbols gives the mixed-index `(1, 3)` Riemann tensor
> `R^ρ_{σμν}` in the commutator convention `[∇_μ, ∇_ν] V^ρ = R^ρ_{σμν} V^σ`.

**`GeneralRelativity.CoordinateMetric.riemannComp`**, a def, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L74).

> Mixed-index components of the coordinate Riemann curvature tensor of a metric on `SpaceTime d`:
> `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} - Γ^ρ_{νλ} Γ^λ_{μσ}`.

```lean
noncomputable def riemannComp {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.riemann`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L82).

> Mixed-index `(1, 3)` Riemann curvature tensor of a coordinate metric on `SpaceTime d`.

```lean
noncomputable def riemann {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    ℝT[d, .up, .down, .down, .down]
```

**`GeneralRelativity.CoordinateMetric.riemannComp_formula`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L88).

> Explicit spacetime-derivative formula for `riemannComp`.

```lean
lemma riemannComp_formula {d : ℕ} (C : CoordinateMetric d)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.riemannComp x ρ σ μ ν =
      ∂_ μ (fun y => C.christoffel y ρ ν σ) x
        - ∂_ ν (fun y => C.christoffel y ρ μ σ) x
        + ∑ l, (C.christoffel x ρ μ l * C.christoffel x l ν σ
              - C.christoffel x ρ ν l * C.christoffel x l μ σ)
```

**`GeneralRelativity.CoordinateMetric.riemann_basis_repr_apply`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L99).

> Standard-basis components of `CoordinateMetric.riemann` agree with `riemannComp`.

```lean
lemma riemann_basis_repr_apply {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.up, .down, .down, .down]) :
    (Tensor.basis _).repr (C.riemann x) b = C.riemannComp x (b 0) (b 1) (b 2) (b 3)
```

**`GeneralRelativity.CoordinateMetric.riemann_eq_riemannOfConnection`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L106).

> The coordinate Riemann tensor equals `riemannOfConnection` evaluated at the metric's
> Christoffel symbols and their spacetime partial derivatives.

```lean
lemma riemann_eq_riemannOfConnection {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    C.riemann x =
      riemannOfConnection (C.christoffel x)
        (fun α a b c => ∂_ α (fun z => C.christoffel z a b c) x)
```

**`GeneralRelativity.CoordinateMetric.riemannComp_skew_last`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L114).

> Antisymmetry of `riemannComp` in its last two curvature indices,
> `R^ρ_{σμν} = -R^ρ_{σνμ}`.

```lean
lemma riemannComp_skew_last {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.riemannComp x ρ σ μ ν = -C.riemannComp x ρ σ ν μ
```

**`GeneralRelativity.CoordinateMetric.riemann_skew_last`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L122).

> Antisymmetry of the coordinate Riemann tensor in its last two curvature indices,
> `R^ρ_{σμν} = -R^ρ_{σνμ}`.

```lean
lemma riemann_skew_last {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    {C.riemann x | ρ σ μ ν = -(C.riemann x | ρ σ ν μ)}ᵀ
```

**`GeneralRelativity.CoordinateMetric.riemannComp_first_bianchi`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L128).

> Algebraic first Bianchi identity for the coordinate Riemann components,
> `R^ρ_{σμν} + R^ρ_{μνσ} + R^ρ_{νσμ} = 0`.

```lean
lemma riemannComp_first_bianchi {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.riemannComp x ρ σ μ ν + C.riemannComp x ρ μ ν σ + C.riemannComp x ρ ν σ μ = 0
```

**`GeneralRelativity.CoordinateMetric.riemann_first_bianchi`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L141).

> Algebraic first Bianchi identity for the coordinate Riemann tensor,
> `R^ρ_{σμν} + R^ρ_{μνσ} + R^ρ_{νσμ} = 0`.

```lean
lemma riemann_first_bianchi {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    {C.riemann x | ρ σ μ ν + C.riemann x | ρ μ ν σ + C.riemann x | ρ ν σ μ}ᵀ = 0
```

### A.1. Agreement with closed-form connection expressions

> When the Christoffel symbols of a metric agree with closed-form connection expressions at or near
> a spacetime point, the coordinate Riemann components can be evaluated directly from
> `riemannOfConnectionComp` using analytic derivatives rather than re-differentiating `g_{ij}`.

**`GeneralRelativity.CoordinateMetric.riemannComp_eq_riemannOfConnectionComp_of_eq`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L164).

> The coordinate Riemann components agree with `riemannOfConnectionComp` when the connection
> coefficients match at the evaluation point and the two partial derivatives `∂_μ Γ^ρ_{νσ}` and
> `∂_ν Γ^ρ_{μσ}` take the supplied values there.

```lean
lemma riemannComp_eq_riemannOfConnectionComp_of_eq {d : ℕ} (C : CoordinateMetric d)
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d)
    (hΓ : ∀ a b c, C.christoffel x a b c = Γ a b c)
    (hd1 : ∂_ μ (fun y => C.christoffel y ρ ν σ) x = dΓ μ ρ ν σ)
    (hd2 : ∂_ ν (fun y => C.christoffel y ρ μ σ) x = dΓ ν ρ μ σ) :
    C.riemannComp x ρ σ μ ν = riemannOfConnectionComp Γ dΓ ρ σ μ ν
```

**`GeneralRelativity.CoordinateMetric.riemannComp_eq_riemannOfConnectionComp_of_eventuallyEq`**, a lemma, [line 180](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L180).

> The coordinate Riemann components agree with `riemannOfConnectionComp` when the connection
> coefficients match at the evaluation point, the differentiated components agree in a neighborhood of
> that point, and their partial derivatives equal the supplied values there.

```lean
lemma riemannComp_eq_riemannOfConnectionComp_of_eventuallyEq {d : ℕ} (C : CoordinateMetric d)
    (G : SpaceTime d → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (x : SpaceTime d) (ρ σ μ ν : Fin 1 ⊕ Fin d)
    (hG : ∀ a b c, C.christoffel x a b c = G x a b c)
    (h1_eq : (fun y => C.christoffel y ρ ν σ) =ᶠ[nhds x] fun y => G y ρ ν σ)
    (h2_eq : (fun y => C.christoffel y ρ μ σ) =ᶠ[nhds x] fun y => G y ρ μ σ)
    (hd1 : ∂_ μ (fun y => G y ρ ν σ) x = dΓ μ ρ ν σ)
    (hd2 : ∂_ ν (fun y => G y ρ μ σ) x = dΓ ν ρ μ σ) :
    C.riemannComp x ρ σ μ ν = riemannOfConnectionComp (G x) dΓ ρ σ μ ν
```

### A.2. Locally constant metrics

> A locally constant metric has identically zero Christoffel symbols in a neighborhood of the
> point, so its coordinate Riemann curvature tensor vanishes there.

**`GeneralRelativity.CoordinateMetric.riemannComp_const`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L205).

> If the metric is constant in a neighborhood of a spacetime point, its coordinate Riemann
> curvature components vanish there.

```lean
lemma riemannComp_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    C.riemannComp x ρ σ μ ν = 0
```

**`GeneralRelativity.CoordinateMetric.riemann_const`**, a lemma, [line 216](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean#L216).

> If the metric is constant in a neighborhood of a spacetime point, its coordinate Riemann
> curvature tensor vanishes there.

```lean
lemma riemann_const {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hg : ∀ᶠ y in nhds x, C.g y = C.g x) :
    C.riemann x = 0
```

## Depends on

- [Coordinate Christoffel symbols](coordinatemetric-christoffel.md)
- [Riemann curvature from connection coefficients](../part-02/riemann-ofconnection.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Riemann.lean)
