---
declaration: module
origin: cited
lean: GeneralRelativity.riemannOfConnectionComp, GeneralRelativity.riemannOfConnection, GeneralRelativity.riemannOfConnectionComp_formula, GeneralRelativity.riemannOfConnection_basis_repr_apply, GeneralRelativity.riemannOfConnectionComp_congr, GeneralRelativity.riemannOfConnectionComp_skew_last, GeneralRelativity.riemannOfConnection_skew_last, GeneralRelativity.riemannOfConnectionComp_first_bianchi
statement: formalized
proof: formalized
---

# Riemann curvature from connection coefficients

The module `PhyslibAlpha.Relativity.General.Riemann.OfConnection`, [PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean): 11 declarations, 11 with a docstring.

> The mixed-index `(1, 3)` Riemann curvature tensor of an affine connection evaluated directly from
> its connection coefficients and their coordinate partial derivatives.

## i. Overview

> In the commutator convention `[∇_μ, ∇_ν] V^ρ = R^ρ_{σμν} V^σ`, the Riemann curvature tensor of a
> linear connection with coefficients `Γ^ρ_{νσ}` and partial derivatives `∂_μ Γ^ρ_{νσ}` has
> components `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} - Γ^ρ_{νλ} Γ^λ_{μσ}`.
> This metric-free construction applies to any affine connection; antisymmetry in the last pair holds
> unconditionally, and the first (algebraic) Bianchi identity holds whenever the connection is
> torsion-free.

## ii. Key results

> - `riemannOfConnectionComp` : explicit component formula `R^ρ_{σμν}` indexed by `Fin 1 ⊕ Fin d`.
> - `riemannOfConnection` : mixed-index `(1, 3)` Riemann curvature tensor of an affine connection.
> - `riemannOfConnection_basis_repr_apply` : standard-basis components of `riemannOfConnection`.
> - `riemannOfConnectionComp_congr` : congruence in the connection coefficients and required partial
>   derivatives.
> - `riemannOfConnection_skew_last` : antisymmetry in the last two curvature indices.
> - `riemannOfConnection_first_bianchi` : first (algebraic) Bianchi identity for torsion-free
>   connection data.
> - `riemannOfConnection_zero` : vanishing curvature tensor for vanishing connection data.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8, Sec. 8.5 &
>   Ch. 13, Sec. 13.5. [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Curvature. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=82). [ref: Carroll1997]

## A. Curvature from explicit connection coefficients

> For a general affine connection with coefficients `Γ^ρ_{νσ}` and coordinate partial derivatives
> `∂_μ Γ^ρ_{νσ}`, the mixed-index `(1, 3)` Riemann curvature tensor is assembled directly without
> referring to a metric.

**`GeneralRelativity.riemannOfConnectionComp`**, a def, [line 74](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L74).

> Component formula for the mixed-index Riemann curvature tensor of an affine connection with
> coefficients `Γ^ρ_{νσ}` and coordinate partial derivatives `∂_α Γ^ρ_{νσ}`:
> `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ} Γ^λ_{νσ} - Γ^ρ_{νλ} Γ^λ_{μσ}`.

```lean
noncomputable def riemannOfConnectionComp {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.riemannOfConnection`**, a def, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L83).

> The mixed-index `(1, 3)` Riemann curvature tensor of a general affine connection given its
> connection coefficients and their coordinate partial derivatives, without requiring a metric.

```lean
noncomputable def riemannOfConnection {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ) :
    ℝT[d, .up, .down, .down, .down]
```

**`GeneralRelativity.riemannOfConnectionComp_formula`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L91).

> Explicit component formula for `riemannOfConnectionComp`.

```lean
lemma riemannOfConnectionComp_formula {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    riemannOfConnectionComp Γ dΓ ρ σ μ ν =
      dΓ μ ρ ν σ - dΓ ν ρ μ σ
        + ∑ l, (Γ ρ μ l * Γ l ν σ - Γ ρ ν l * Γ l μ σ)
```

**`GeneralRelativity.riemannOfConnection_basis_repr_apply`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L102).

> Standard-basis components of `riemannOfConnection`.

```lean
lemma riemannOfConnection_basis_repr_apply {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (b : ComponentIdx (S := realLorentzTensor d) ![.up, .down, .down, .down]) :
    (Tensor.basis _).repr (riemannOfConnection Γ dΓ) b =
      riemannOfConnectionComp Γ dΓ (b 0) (b 1) (b 2) (b 3)
```

**`GeneralRelativity.riemannOfConnectionComp_congr`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L112).

> `riemannOfConnectionComp` depends only on the connection coefficients and the two partial
> derivatives `∂_μ Γ^ρ_{νσ}` and `∂_ν Γ^ρ_{μσ}`.

```lean
lemma riemannOfConnectionComp_congr {d : ℕ}
    {Γ Γ' : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ}
    {dΓ dΓ' : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ}
    (ρ σ μ ν : Fin 1 ⊕ Fin d)
    (hΓ : ∀ a b c, Γ a b c = Γ' a b c)
    (hd1 : dΓ μ ρ ν σ = dΓ' μ ρ ν σ) (hd2 : dΓ ν ρ μ σ = dΓ' ν ρ μ σ) :
    riemannOfConnectionComp Γ dΓ ρ σ μ ν = riemannOfConnectionComp Γ' dΓ' ρ σ μ ν
```

**`GeneralRelativity.riemannOfConnectionComp_skew_last`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L126).

> Antisymmetry of `riemannOfConnectionComp` in its last two curvature indices,
> `R^ρ_{σμν} = -R^ρ_{σνμ}`.

```lean
lemma riemannOfConnectionComp_skew_last {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    riemannOfConnectionComp Γ dΓ ρ σ μ ν = -riemannOfConnectionComp Γ dΓ ρ σ ν μ
```

**`GeneralRelativity.riemannOfConnection_skew_last`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L140).

> Antisymmetry of the affine-connection Riemann tensor in its last two curvature indices,
> `R^ρ_{σμν} = -R^ρ_{σνμ}`.

```lean
lemma riemannOfConnection_skew_last {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ) :
    {riemannOfConnection Γ dΓ | ρ σ μ ν = -(riemannOfConnection Γ dΓ | ρ σ ν μ)}ᵀ
```

**`GeneralRelativity.riemannOfConnectionComp_first_bianchi`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L153).

> First (algebraic) Bianchi identity `R^ρ_{σμν} + R^ρ_{μνσ} + R^ρ_{νσμ} = 0` for any
> torsion-free connection whose coefficients and partial derivatives are symmetric in their lower two
> indices.

```lean
lemma riemannOfConnectionComp_first_bianchi {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (ρ σ μ ν : Fin 1 ⊕ Fin d)
    (hΓ : ∀ k i j, Γ k i j = Γ k j i)
    (hdΓ : ∀ a k i j, dΓ a k i j = dΓ a k j i) :
    riemannOfConnectionComp Γ dΓ ρ σ μ ν + riemannOfConnectionComp Γ dΓ ρ μ ν σ +
      riemannOfConnectionComp Γ dΓ ρ ν σ μ = 0
```

**`GeneralRelativity.riemannOfConnection_first_bianchi`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L176).

> First (algebraic) Bianchi identity `R^ρ_{σμν} + R^ρ_{μνσ} + R^ρ_{νσμ} = 0` for any
> torsion-free affine connection.

```lean
lemma riemannOfConnection_first_bianchi {d : ℕ}
    (Γ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (dΓ : (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → (Fin 1 ⊕ Fin d) → ℝ)
    (hΓ : ∀ k i j, Γ k i j = Γ k j i)
    (hdΓ : ∀ a k i j, dΓ a k i j = dΓ a k j i) :
    {riemannOfConnection Γ dΓ | ρ σ μ ν + riemannOfConnection Γ dΓ | ρ μ ν σ +
      riemannOfConnection Γ dΓ | ρ ν σ μ}ᵀ = 0
```

**`GeneralRelativity.riemannOfConnectionComp_zero`**, a lemma, [line 195](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L195).

> Vanishing curvature components when both the connection coefficients and their partial
> derivatives vanish.

```lean
lemma riemannOfConnectionComp_zero {d : ℕ} (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    riemannOfConnectionComp (fun _ _ _ => 0) (fun _ _ _ _ => 0) ρ σ μ ν = 0
```

**`GeneralRelativity.riemannOfConnection_zero`**, a lemma, [line 203](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean#L203).

> Vanishing curvature tensor when both the connection coefficients and their partial derivatives
> vanish.

```lean
lemma riemannOfConnection_zero {d : ℕ} :
    riemannOfConnection (d := d) (fun _ _ _ => 0) (fun _ _ _ _ => 0) = 0
```

## Depends on

- [Physlib.Relativity.Tensors.RealTensor.Basic](../../../../physlib/relativity/tensors/part-03/realtensor-basic.md)

## Proof depends on

- [Reindexing inverse helpers for tensor permutations](../../tensors/reindexing.md)

## Sources

- [PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/OfConnection.lean)
