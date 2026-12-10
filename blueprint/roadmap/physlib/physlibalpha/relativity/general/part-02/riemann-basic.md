---
declaration: module
origin: cited
lean: GeneralRelativity.RiemannTensor, GeneralRelativity.RiemannTensor.comp, GeneralRelativity.RiemannTensor.basis_repr_apply, GeneralRelativity.RiemannTensor.basis_repr_skew_first, GeneralRelativity.RiemannTensor.basis_repr_skew_last, GeneralRelativity.RiemannTensor.basis_repr_pair_symm, GeneralRelativity.RiemannTensor.basis_repr_first_bianchi, GeneralRelativity.RiemannTensor.comp_skew_last
statement: formalized
proof: formalized
---

# Covariant Riemann curvature tensor

The module `PhyslibAlpha.Relativity.General.Riemann.Basic`, [PhyslibAlpha/Relativity/General/Riemann/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean): 24 declarations, 24 with a docstring.

> Covariant `(0, 4)` Riemann curvature tensor with its algebraic symmetries and flat-spacetime
> specialization.

## i. Overview

> The Riemann curvature tensor measures spacetime curvature and geodesic (tidal) deviation; in flat
> spacetime (`RiemannTensor.flat`), all curvature vanishes identically. Represented as an
> all-covariant `(0, 4)` real Lorentz tensor `R_{ρσμν}`, it satisfies three defining algebraic
> symmetries: antisymmetry in the last pair (`R_{ρσμν} = -R_{ρσνμ}`), pair-exchange symmetry
> (`R_{ρσμν} = R_{μνρσ}`), and the first (algebraic) Bianchi identity
> (`R_{ρσμν} + R_{ρμνσ} + R_{ρνσμ} = 0`). Antisymmetry in the first pair (`RiemannTensor.skew_first`)
> follows from pair symmetry and last-pair antisymmetry, while `RiemannTensor.pair_symm_of_skew` and
> `RiemannTensor.ofSkew` derive pair symmetry whenever both index-pair antisymmetries and the first
> Bianchi identity hold.

## ii. Key results

> - `RiemannTensor` : all-covariant `(0, 4)` Riemann curvature tensor carrying last-pair
>   antisymmetry, pair symmetry, and the first Bianchi identity.
> - `RiemannTensor.comp` : standard-basis components `R_{ρσμν}` indexed by `Fin 1 ⊕ Fin d`.
> - `RiemannTensor.pair_symm_of_skew_comp`, `RiemannTensor.pair_symm_of_skew` : pair-exchange
>   symmetry derived from antisymmetry in both index pairs and the first Bianchi identity.
> - `RiemannTensor.ofSkew` : constructs a covariant Riemann tensor from both index-pair
>   antisymmetries and the first Bianchi identity.
> - `RiemannTensor.flat`, `RiemannTensor.flat_tensor`, `RiemannTensor.flat_comp` : the zero
>   curvature tensor of flat spacetime.
> - `RiemannTensor.skew_first`, `RiemannTensor.swap_mixed` : first-pair antisymmetry and
>   simultaneous pair-internal swap symmetry.
> - `RiemannTensor.zero_of_repeated_first`, `RiemannTensor.zero_of_repeated_last` : vanishing of
>   components with repeated indices in either pair.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 11, Sec. 11.4 &
>   Ch. 13, Sec. 13.5. [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Curvature. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=85). [ref: Carroll1997]

## A. The covariant Riemann curvature tensor

> The algebraic symmetries of the covariant Riemann tensor `R_{ρσμν}` are interdependent: last-pair
> antisymmetry, pair-exchange symmetry, and the first Bianchi identity force antisymmetry in the
> first pair, while antisymmetry in both index pairs together with the first Bianchi identity
> implies pair-exchange symmetry (`RiemannTensor.ofSkew`).

**`GeneralRelativity.RiemannTensor`**, a structure, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L84).

> All-covariant `(0, 4)` Riemann curvature tensor in `(1 + d)` spacetime dimensions, carrying
> last-pair antisymmetry, pair-exchange symmetry, and the first (algebraic) Bianchi identity.

```lean
structure RiemannTensor (d : ℕ := 3) where
  /-- Underlying covariant `(0, 4)` tensor `R_{ρσμν}`. -/
  tensor : ℝT[d, .down, .down, .down, .down]
  /-- Antisymmetry in the last pair of indices: `R_{ρσμν} = -R_{ρσνμ}`. -/
  skew_last : {tensor | ρ σ μ ν = -(tensor | ρ σ ν μ)}ᵀ
  /-- Symmetry under exchange of the first and second index pairs: `R_{ρσμν} = R_{μνρσ}`. -/
  pair_symm : {tensor | ρ σ μ ν = tensor | μ ν ρ σ}ᵀ
  /-- First (algebraic) Bianchi identity: `R_{ρσμν} + R_{ρμνσ} + R_{ρνσμ} = 0`. -/
  first_bianchi : {tensor | ρ σ μ ν + tensor | ρ μ ν σ + tensor | ρ ν σ μ}ᵀ = 0
```

**`GeneralRelativity.RiemannTensor.comp`**, a def, [line 101](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L101).

> Covariant component `R_{ρσμν}` in the standard basis.

```lean
noncomputable def comp {d : ℕ} (R : RiemannTensor d) (ρ σ μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.RiemannTensor.basis_repr_apply`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L105).

> Standard-basis evaluation of a covariant Riemann tensor matches `comp`.

```lean
lemma basis_repr_apply {d : ℕ} (R : RiemannTensor d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.down, .down, .down, .down]) :
    (Tensor.basis _).repr R.tensor b = R.comp (b 0) (b 1) (b 2) (b 3)
```

### A.1. Component symmetries of covariant four-index tensors

> Translating index-permutation identities on any `(0, 4)` real Lorentz tensor into component
> identities on the standard basis.

**`GeneralRelativity.RiemannTensor.basis_repr_skew_first`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L123).

> Extract first-pair antisymmetry on standard-basis components from a tensor identity.

```lean
lemma basis_repr_skew_first {d : ℕ} (T : ℝT[d, .down, .down, .down, .down])
    (hskew : {T | ρ σ μ ν = -(T | σ ρ μ ν)}ᵀ) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    (Tensor.basis _).repr T ![ρ, σ, μ, ν] = -(Tensor.basis _).repr T ![σ, ρ, μ, ν]
```

**`GeneralRelativity.RiemannTensor.basis_repr_skew_last`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L136).

> Extract last-pair antisymmetry on standard-basis components from a tensor identity.

```lean
lemma basis_repr_skew_last {d : ℕ} (T : ℝT[d, .down, .down, .down, .down])
    (hskew : {T | ρ σ μ ν = -(T | ρ σ ν μ)}ᵀ) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    (Tensor.basis _).repr T ![ρ, σ, μ, ν] = -(Tensor.basis _).repr T ![ρ, σ, ν, μ]
```

**`GeneralRelativity.RiemannTensor.basis_repr_pair_symm`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L149).

> Extract pair-exchange symmetry on standard-basis components from a tensor identity.

```lean
lemma basis_repr_pair_symm {d : ℕ} (T : ℝT[d, .down, .down, .down, .down])
    (hpair : {T | ρ σ μ ν = T | μ ν ρ σ}ᵀ) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    (Tensor.basis _).repr T ![ρ, σ, μ, ν] = (Tensor.basis _).repr T ![μ, ν, ρ, σ]
```

**`GeneralRelativity.RiemannTensor.basis_repr_first_bianchi`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L162).

> Extract the cyclic first Bianchi identity on standard-basis components from a tensor
> identity.

```lean
lemma basis_repr_first_bianchi {d : ℕ} (T : ℝT[d, .down, .down, .down, .down])
    (hbianchi : {T | ρ σ μ ν + T | ρ μ ν σ + T | ρ ν σ μ}ᵀ = 0) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    (Tensor.basis _).repr T ![ρ, σ, μ, ν] + (Tensor.basis _).repr T ![ρ, μ, ν, σ] +
      (Tensor.basis _).repr T ![ρ, ν, σ, μ] = 0
```

**`GeneralRelativity.RiemannTensor.comp_skew_last`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L179).

> Component form of last-pair antisymmetry: `R_{ρσμν} = -R_{ρσνμ}`.

```lean
lemma comp_skew_last {d : ℕ} (R : RiemannTensor d) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    R.comp ρ σ μ ν = -R.comp ρ σ ν μ
```

**`GeneralRelativity.RiemannTensor.comp_pair_symm`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L184).

> Component form of pair-exchange symmetry: `R_{ρσμν} = R_{μνρσ}`.

```lean
lemma comp_pair_symm {d : ℕ} (R : RiemannTensor d) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    R.comp ρ σ μ ν = R.comp μ ν ρ σ
```

**`GeneralRelativity.RiemannTensor.comp_first_bianchi`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L190).

> Component form of the first (algebraic) Bianchi identity:
> `R_{ρσμν} + R_{ρμνσ} + R_{ρνσμ} = 0`.

```lean
lemma comp_first_bianchi {d : ℕ} (R : RiemannTensor d) (ρ σ μ ν : Fin 1 ⊕ Fin d) :
    R.comp ρ σ μ ν + R.comp ρ μ ν σ + R.comp ρ ν σ μ = 0
```

### A.2. Pair symmetry and flat spacetime

> Pair-exchange symmetry follows algebraically from antisymmetry in both index pairs together with
> the first Bianchi identity; in flat spacetime, all curvature vanishes identically.

**`GeneralRelativity.RiemannTensor.pair_symm_of_skew_comp`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L205).

> Derive pair-exchange symmetry `R_{ijkl} = R_{klij}` for a component function from antisymmetry
> in the first pair, antisymmetry in the last pair, and the first Bianchi identity.

```lean
lemma pair_symm_of_skew_comp {ι : Type*} (comp : ι → ι → ι → ι → ℝ)
    (skew_first : ∀ i j k l, comp i j k l = -comp j i k l)
    (skew_last : ∀ i j k l, comp i j k l = -comp i j l k)
    (first_bianchi : ∀ i j k l, comp i j k l + comp i k l j + comp i l j k = 0)
    (i j k l : ι) : comp i j k l = comp k l i j
```

**`GeneralRelativity.RiemannTensor.pair_symm_of_skew`**, a lemma, [line 225](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L225).

> Pair-exchange symmetry `R_{ρσμν} = R_{μνρσ}` derived from antisymmetry in both index pairs
> and the first Bianchi identity.

```lean
lemma pair_symm_of_skew {d : ℕ} (T : ℝT[d, .down, .down, .down, .down])
    (skew_first : {T | ρ σ μ ν = -(T | σ ρ μ ν)}ᵀ)
    (skew_last : {T | ρ σ μ ν = -(T | ρ σ ν μ)}ᵀ)
    (first_bianchi : {T | ρ σ μ ν + T | ρ μ ν σ + T | ρ ν σ μ}ᵀ = 0) :
    {T | ρ σ μ ν = T | μ ν ρ σ}ᵀ
```

**`GeneralRelativity.RiemannTensor.ofSkew`**, a def, [line 248](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L248).

> Construct a covariant Riemann tensor from antisymmetry in both index pairs and the first
> Bianchi identity, deriving pair symmetry `R_{ρσμν} = R_{μνρσ}` by cyclic summation.

```lean
def ofSkew {d : ℕ} (T : ℝT[d, .down, .down, .down, .down])
    (skew_first : {T | ρ σ μ ν = -(T | σ ρ μ ν)}ᵀ)
    (skew_last : {T | ρ σ μ ν = -(T | ρ σ ν μ)}ᵀ)
    (first_bianchi : {T | ρ σ μ ν + T | ρ μ ν σ + T | ρ ν σ μ}ᵀ = 0) :
    RiemannTensor d
```

**`GeneralRelativity.RiemannTensor.flat`**, a def, [line 259](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L259).

> The zero Riemann curvature tensor of flat spacetime.

```lean
def flat (d : ℕ := 3) : RiemannTensor d
```

**`GeneralRelativity.RiemannTensor.flat_tensor`**, a lemma, [line 267](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L267).

> The flat-spacetime curvature tensor vanishes identically.

```lean
lemma flat_tensor {d : ℕ} : (flat d).tensor = 0
```

**`GeneralRelativity.RiemannTensor.flat_comp`**, a lemma, [line 271](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L271).

> Every component of the flat-spacetime curvature tensor vanishes.

```lean
lemma flat_comp {d : ℕ} (ρ σ μ ν : Fin 1 ⊕ Fin d) : (flat d).comp ρ σ μ ν = 0
```

### A.3. Algebraic symmetries and vanishing components

> The algebraic identities carried by a covariant Riemann tensor — antisymmetry in the last pair,
> symmetry under exchange of the two pairs, and the first Bianchi identity — force antisymmetry in the
> first pair and force every component with a repeated index to vanish.

**`GeneralRelativity.RiemannTensor.ext`**, a lemma, [line 288](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L288).

> Two covariant Riemann tensors are equal when their underlying curvature tensors agree.

```lean
lemma ext {R S : RiemannTensor d} (h : R.tensor = S.tensor) : R = S
```

**`GeneralRelativity.RiemannTensor.ext_comp`**, a lemma, [line 295](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L295).

> Two covariant Riemann tensors are equal when all of their covariant components agree.

```lean
lemma ext_comp {R S : RiemannTensor d}
    (h : ∀ ρ σ μ ν, R.comp ρ σ μ ν = S.comp ρ σ μ ν) : R = S
```

**`GeneralRelativity.RiemannTensor.comp_skew_first`**, a lemma, [line 305](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L305).

> Component form of antisymmetry in the first index pair (`R_{ρσμν} = -R_{σρμν}`), following
> from pair symmetry and antisymmetry in the last pair.

```lean
lemma comp_skew_first (ρ σ μ ν : Fin 1 ⊕ Fin d) : R.comp ρ σ μ ν = -R.comp σ ρ μ ν
```

**`GeneralRelativity.RiemannTensor.skew_first`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L314).

> Antisymmetry of the covariant Riemann tensor in its first index pair,
> `R_{ρσμν} = -R_{σρμν}`.

```lean
lemma skew_first : {R.tensor | ρ σ μ ν = -(R.tensor | σ ρ μ ν)}ᵀ
```

**`GeneralRelativity.RiemannTensor.zero_of_repeated_first`**, a lemma, [line 323](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L323).

> A component with repeated indices in the first pair vanishes (`R_{ρρμν} = 0`).

```lean
lemma zero_of_repeated_first (ρ μ ν : Fin 1 ⊕ Fin d) : R.comp ρ ρ μ ν = 0
```

**`GeneralRelativity.RiemannTensor.zero_of_repeated_last`**, a lemma, [line 328](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L328).

> A component with repeated indices in the last pair vanishes (`R_{ρσμμ} = 0`).

```lean
lemma zero_of_repeated_last (ρ σ μ : Fin 1 ⊕ Fin d) : R.comp ρ σ μ μ = 0
```

**`GeneralRelativity.RiemannTensor.comp_swap_mixed`**, a lemma, [line 334](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L334).

> Simultaneously swapping the two indices within the first pair and within the last pair
> preserves every component (`R_{ρσμν} = R_{σρνμ}`).

```lean
lemma comp_swap_mixed (ρ σ μ ν : Fin 1 ⊕ Fin d) : R.comp ρ σ μ ν = R.comp σ ρ ν μ
```

**`GeneralRelativity.RiemannTensor.swap_mixed`**, a lemma, [line 340](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean#L340).

> Simultaneously swapping the two indices within each pair preserves the covariant Riemann tensor,
> `R_{ρσμν} = R_{σρνμ}`.

```lean
lemma swap_mixed : {R.tensor | ρ σ μ ν = R.tensor | σ ρ ν μ}ᵀ
```

## Depends on

- [Physlib.Relativity.Tensors.RealTensor.Basic](../../../../physlib/relativity/tensors/part-03/realtensor-basic.md)

## Proof depends on

- [Reindexing inverse helpers for tensor permutations](../../tensors/reindexing.md)

## Sources

- [PhyslibAlpha/Relativity/General/Riemann/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/Riemann/Basic.lean)
