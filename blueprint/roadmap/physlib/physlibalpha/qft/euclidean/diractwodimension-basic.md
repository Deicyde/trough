---
declaration: module
origin: cited
lean: Euclidean.DiracTwoDimension, Euclidean.DiracTwoDimension.decomposeEquiv, Euclidean.DiracTwoDimension.decomposeEquiv_apply_zero, Euclidean.DiracTwoDimension.decomposeEquiv_apply_one, Euclidean.DiracTwoDimension.zero_positiveChirality, Euclidean.DiracTwoDimension.zero_negativeChirality, Euclidean.DiracTwoDimension.add_positiveChirality, Euclidean.DiracTwoDimension.add_negativeChirality
statement: formalized
proof: formalized
---

# Two-dimensional Euclidean Dirac spinors

The module `PhyslibAlpha.QFT.Euclidean.DiracTwoDimension.Basic`, [PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean): 46 declarations (6 instances with no name), 13 with a docstring.

> Two-component chiral Dirac spinors in two-dimensional Euclidean spacetime, together with their
> vector and axial U(1) representations.

## i. Overview

> In four-dimensional Minkowski spacetime, `Fermion.Dirac` in `Physlib.Relativity.Fermions.Dirac`
> models four-component Dirac spinors built from two Weyl components. In two-dimensional Euclidean
> spacetime, a Dirac spinor has only two complex components, corresponding to positive and negative
> chirality.
>
> This module defines the spinor space `DiracTwoDimension` and its complex vector-space structure.
> It constructs the chiral basis `chiralBasis` and the matrix equivalence `endomorphismEquivMatrix`
> identifying linear operators on spinors with `2 × 2` complex matrices.
>
> We also record two standard physical structures from Physlib. First, `statistic` marks the spinor
> as `FieldStatistic.fermionic`, giving exchange sign `-1`. Second, using `GlobalGaugeGroup.U1`, we
> construct `vectorRepresentation` and `axialRepresentation`. The vector representation multiplies
> both chiral components by the same phase. The axial representation multiplies positive and
> negative chiralities by opposite phases, realizing both chiral U(1) transformations and Euclidean
> `Spin(2)` spinor rotations.

## ii. Key results

> - `DiracTwoDimension` : two-component Euclidean Dirac spinor with positive and negative chirality
>   components.
> - `DiracTwoDimension.decomposeLinearEquiv`, `DiracTwoDimension.chiralBasis` : identification with
>   `Fin 2 → ℂ` and its chiral basis.
> - `DiracTwoDimension.endomorphismEquivMatrix` : algebra equivalence between
>   `Module.End ℂ DiracTwoDimension` and `Matrix (Fin 2) (Fin 2) ℂ`.
> - `DiracTwoDimension.statistic`, `DiracTwoDimension.statistic_exchangeSign` : fermionic field
>   statistics via `FieldStatistic.fermionic`.
> - `DiracTwoDimension.vectorRepresentation`, `DiracTwoDimension.axialRepresentation` : global
>   vector and axial `GlobalGaugeGroup.U1` representations on `DiracTwoDimension`.

## iv. References

> * M. Stone, *Gamma matrices, Majorana fermions, and discrete symmetries in Minkowski and
>   Euclidean signature*, Section 2 (https://arxiv.org/pdf/2009.00518).
>   [ref: stone\_2020\_gamma\_matrices]

## A. The two-dimensional Euclidean Dirac spinor

> A two-dimensional Euclidean Dirac spinor is specified in the chirality basis by its positive- and
> negative-chirality complex components.

**`Euclidean.DiracTwoDimension`**, a structure, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L83).

> A two-component Dirac spinor in two-dimensional Euclidean spacetime, written in the chirality
> basis.

```lean
structure DiracTwoDimension where
  /-- The positive-chirality spinor component. -/
  positiveChirality : ℂ
  /-- The negative-chirality spinor component. -/
  negativeChirality : ℂ
```

## B. Vector-space structure and chiral basis

> The spinor space inherits its complex vector-space structure componentwise from `Fin 2 → ℂ`.
> Index `0` corresponds to `positiveChirality` and index `1` corresponds to `negativeChirality`.

**`Euclidean.DiracTwoDimension.decomposeEquiv`**, a def, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L102).

> Identification of a two-dimensional Euclidean Dirac spinor with its two chiral coordinates
> in `Fin 2 → ℂ`.

```lean
def decomposeEquiv : DiracTwoDimension ≃ (Fin 2 → ℂ)
```

**`Euclidean.DiracTwoDimension.decomposeEquiv_apply_zero`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L113).

```lean
lemma decomposeEquiv_apply_zero (ψ : DiracTwoDimension) :
    decomposeEquiv ψ 0 = ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.decomposeEquiv_apply_one`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L117).

```lean
lemma decomposeEquiv_apply_one (ψ : DiracTwoDimension) :
    decomposeEquiv ψ 1 = ψ.negativeChirality
```

**An instance with no name**, [line 120](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L120).

```lean
instance : Zero DiracTwoDimension
```

**An instance with no name**, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L122).

```lean
instance : Add DiracTwoDimension
```

**An instance with no name**, [line 126](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L126).

```lean
instance : Neg DiracTwoDimension
```

**An instance with no name**, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L129).

```lean
instance : Sub DiracTwoDimension
```

**An instance with no name**, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L133).

```lean
instance : AddCommGroup DiracTwoDimension
```

**An instance with no name**, [line 143](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L143).

```lean
instance : Module ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.zero_positiveChirality`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L153).

```lean
lemma zero_positiveChirality : (0 : DiracTwoDimension).positiveChirality = 0
```

**`Euclidean.DiracTwoDimension.zero_negativeChirality`**, a lemma, [line 156](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L156).

```lean
lemma zero_negativeChirality : (0 : DiracTwoDimension).negativeChirality = 0
```

**`Euclidean.DiracTwoDimension.add_positiveChirality`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L159).

```lean
lemma add_positiveChirality (ψ₁ ψ₂ : DiracTwoDimension) :
    (ψ₁ + ψ₂).positiveChirality = ψ₁.positiveChirality + ψ₂.positiveChirality
```

**`Euclidean.DiracTwoDimension.add_negativeChirality`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L163).

```lean
lemma add_negativeChirality (ψ₁ ψ₂ : DiracTwoDimension) :
    (ψ₁ + ψ₂).negativeChirality = ψ₁.negativeChirality + ψ₂.negativeChirality
```

**`Euclidean.DiracTwoDimension.neg_positiveChirality`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L167).

```lean
lemma neg_positiveChirality (ψ : DiracTwoDimension) :
    (-ψ).positiveChirality = -ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.neg_negativeChirality`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L171).

```lean
lemma neg_negativeChirality (ψ : DiracTwoDimension) :
    (-ψ).negativeChirality = -ψ.negativeChirality
```

**`Euclidean.DiracTwoDimension.smul_positiveChirality`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L175).

```lean
lemma smul_positiveChirality (a : ℂ) (ψ : DiracTwoDimension) :
    (a • ψ).positiveChirality = a * ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.smul_negativeChirality`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L179).

```lean
lemma smul_negativeChirality (a : ℂ) (ψ : DiracTwoDimension) :
    (a • ψ).negativeChirality = a * ψ.negativeChirality
```

**`Euclidean.DiracTwoDimension.decomposeLinearEquiv`**, a def, [line 184](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L184).

> The complex linear equivalence between `DiracTwoDimension` and its chiral coordinates
> `Fin 2 → ℂ`.

```lean
def decomposeLinearEquiv : DiracTwoDimension ≃ₗ[ℂ] (Fin 2 → ℂ)
```

**`Euclidean.DiracTwoDimension.decomposeLinearEquiv_apply_zero`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L194).

```lean
lemma decomposeLinearEquiv_apply_zero (ψ : DiracTwoDimension) :
    decomposeLinearEquiv ψ 0 = ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.decomposeLinearEquiv_apply_one`**, a lemma, [line 198](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L198).

```lean
lemma decomposeLinearEquiv_apply_one (ψ : DiracTwoDimension) :
    decomposeLinearEquiv ψ 1 = ψ.negativeChirality
```

**`Euclidean.DiracTwoDimension.decomposeLinearEquiv_symm_positiveChirality`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L202).

```lean
lemma decomposeLinearEquiv_symm_positiveChirality (v : Fin 2 → ℂ) :
    (decomposeLinearEquiv.symm v).positiveChirality = v 0
```

**`Euclidean.DiracTwoDimension.decomposeLinearEquiv_symm_negativeChirality`**, a lemma, [line 206](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L206).

```lean
lemma decomposeLinearEquiv_symm_negativeChirality (v : Fin 2 → ℂ) :
    (decomposeLinearEquiv.symm v).negativeChirality = v 1
```

**`Euclidean.DiracTwoDimension.chiralBasis`**, a def, [line 211](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L211).

> The chiral basis of `DiracTwoDimension`. Basis vector `0` is `⟨1, 0⟩` (positive chirality)
> and basis vector `1` is `⟨0, 1⟩` (negative chirality).

```lean
def chiralBasis : Module.Basis (Fin 2) ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.chiralBasis_zero`**, a lemma, [line 215](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L215).

```lean
lemma chiralBasis_zero : chiralBasis 0 = ⟨1, 0⟩
```

**`Euclidean.DiracTwoDimension.chiralBasis_one`**, a lemma, [line 219](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L219).

```lean
lemma chiralBasis_one : chiralBasis 1 = ⟨0, 1⟩
```

**`Euclidean.DiracTwoDimension.chiralBasis_repr_apply_zero`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L223).

```lean
lemma chiralBasis_repr_apply_zero (ψ : DiracTwoDimension) :
    chiralBasis.repr ψ 0 = ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.chiralBasis_repr_apply_one`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L228).

```lean
lemma chiralBasis_repr_apply_one (ψ : DiracTwoDimension) :
    chiralBasis.repr ψ 1 = ψ.negativeChirality
```

**`Euclidean.DiracTwoDimension.endomorphismEquivMatrix`**, a def, [line 234](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L234).

> The algebra equivalence identifying `ℂ`-linear endomorphisms of `DiracTwoDimension` with
> `2 × 2` complex matrices in `chiralBasis`.

```lean
def endomorphismEquivMatrix : Module.End ℂ DiracTwoDimension ≃ₐ[ℂ] Matrix (Fin 2) (Fin 2) ℂ
```

**`Euclidean.DiracTwoDimension.endomorphismEquivMatrix_apply`**, a lemma, [line 237](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L237).

```lean
lemma endomorphismEquivMatrix_apply (f : Module.End ℂ DiracTwoDimension) :
    endomorphismEquivMatrix f = LinearMap.toMatrix chiralBasis chiralBasis f
```

**`Euclidean.DiracTwoDimension.endomorphismEquivMatrix_mulVec`**, a lemma, [line 242](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L242).

> The matrix action of `endomorphismEquivMatrix f` on the chiral coordinates of `ψ` gives the
> chiral coordinates of `f ψ`.

```lean
lemma endomorphismEquivMatrix_mulVec (f : Module.End ℂ DiracTwoDimension)
    (ψ : DiracTwoDimension) :
    endomorphismEquivMatrix f *ᵥ decomposeLinearEquiv ψ = decomposeLinearEquiv (f ψ)
```

## C. Fermionic statistics

> A two-dimensional Euclidean Dirac spinor obeys fermionic exchange statistics.

**`Euclidean.DiracTwoDimension.statistic`**, a def, [line 257](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L257).

> The field statistics of a two-dimensional Euclidean Dirac spinor.

```lean
def statistic : FieldStatistic
```

**`Euclidean.DiracTwoDimension.statistic_exchangeSign`**, a lemma, [line 261](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L261).

> Exchanging two identical Dirac spinor fields produces the fermionic exchange sign `-1`.

```lean
lemma statistic_exchangeSign : FieldStatistic.exchangeSign statistic statistic = -1
```

## D. Vector and axial U(1) representations

> The global gauge group `GlobalGaugeGroup.U1` acts on `DiracTwoDimension` in two canonical ways.
> The vector representation multiplies both chiral components by the same phase `u`. The axial
> representation multiplies `positiveChirality` by `u` and `negativeChirality` by `u⁻¹`, which
> also describes two-dimensional Euclidean `Spin(2)` spinor rotations.

**`Euclidean.DiracTwoDimension.u1Phase`**, a def, [line 276](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L276).

> The complex phase extracted from an element `g` of `GlobalGaugeGroup.U1.toSubgroup`.

```lean
def u1Phase (g : GlobalGaugeGroup.U1.toSubgroup) : ℂ
```

**`Euclidean.DiracTwoDimension.u1Phase_one`**, a lemma, [line 280](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L280).

```lean
lemma u1Phase_one : u1Phase 1 = 1
```

**`Euclidean.DiracTwoDimension.u1Phase_mul`**, a lemma, [line 284](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L284).

```lean
lemma u1Phase_mul (g₁ g₂ : GlobalGaugeGroup.U1.toSubgroup) :
    u1Phase (g₁ * g₂) = u1Phase g₁ * u1Phase g₂
```

**`Euclidean.DiracTwoDimension.u1Phase_inv_mul`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L289).

```lean
lemma u1Phase_inv_mul (g : GlobalGaugeGroup.U1.toSubgroup) :
    u1Phase g⁻¹ * u1Phase g = 1
```

**`Euclidean.DiracTwoDimension.u1Phase_mul_inv`**, a lemma, [line 294](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L294).

```lean
lemma u1Phase_mul_inv (g : GlobalGaugeGroup.U1.toSubgroup) :
    u1Phase g * u1Phase g⁻¹ = 1
```

**`Euclidean.DiracTwoDimension.vectorRepresentation`**, a def, [line 300](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L300).

> The vector U(1) representation on `DiracTwoDimension`. An element `g` of
> `GlobalGaugeGroup.U1` multiplies both chiral components by `u1Phase g`.

```lean
def vectorRepresentation :
    Representation ℂ GlobalGaugeGroup.U1.toSubgroup DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.vectorRepresentation_positiveChirality`**, a lemma, [line 309](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L309).

```lean
lemma vectorRepresentation_positiveChirality (g : GlobalGaugeGroup.U1.toSubgroup)
    (ψ : DiracTwoDimension) :
    (vectorRepresentation g ψ).positiveChirality = u1Phase g * ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.vectorRepresentation_negativeChirality`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L314).

```lean
lemma vectorRepresentation_negativeChirality (g : GlobalGaugeGroup.U1.toSubgroup)
    (ψ : DiracTwoDimension) :
    (vectorRepresentation g ψ).negativeChirality = u1Phase g * ψ.negativeChirality
```

**`Euclidean.DiracTwoDimension.vectorRepresentation_toMatrix`**, a lemma, [line 320](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L320).

> In `chiralBasis`, `vectorRepresentation g` is the scalar matrix `u1Phase g • 1`.

```lean
lemma vectorRepresentation_toMatrix (g : GlobalGaugeGroup.U1.toSubgroup) :
    endomorphismEquivMatrix (vectorRepresentation g) =
      u1Phase g • (1 : Matrix (Fin 2) (Fin 2) ℂ)
```

**`Euclidean.DiracTwoDimension.axialRepresentation`**, a def, [line 330](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L330).

> The axial U(1) representation on `DiracTwoDimension`. An element `g` of
> `GlobalGaugeGroup.U1` multiplies `positiveChirality` by `u1Phase g` and `negativeChirality` by
> `u1Phase g⁻¹`.

```lean
def axialRepresentation :
    Representation ℂ GlobalGaugeGroup.U1.toSubgroup DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.axialRepresentation_positiveChirality`**, a lemma, [line 346](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L346).

```lean
lemma axialRepresentation_positiveChirality (g : GlobalGaugeGroup.U1.toSubgroup)
    (ψ : DiracTwoDimension) :
    (axialRepresentation g ψ).positiveChirality = u1Phase g * ψ.positiveChirality
```

**`Euclidean.DiracTwoDimension.axialRepresentation_negativeChirality`**, a lemma, [line 351](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L351).

```lean
lemma axialRepresentation_negativeChirality (g : GlobalGaugeGroup.U1.toSubgroup)
    (ψ : DiracTwoDimension) :
    (axialRepresentation g ψ).negativeChirality = u1Phase g⁻¹ * ψ.negativeChirality
```

**`Euclidean.DiracTwoDimension.axialRepresentation_toMatrix`**, a lemma, [line 358](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean#L358).

> In `chiralBasis`, `axialRepresentation g` is the diagonal matrix
> `diagonal ![u1Phase g, u1Phase g⁻¹]`.

```lean
lemma axialRepresentation_toMatrix (g : GlobalGaugeGroup.U1.toSubgroup) :
    endomorphismEquivMatrix (axialRepresentation g) =
      Matrix.diagonal ![u1Phase g, u1Phase g⁻¹]
```

## Depends on

- [The global gauge group U(1)](../../../physlib/classicalfieldtheory/gaugetheory/globalgaugegroup-u1.md)
- [Exchange sign for field statistics](../../../physlib/qft/perturbationtheory/part-01/fieldstatistics-exchangesign.md)

## Sources

- [PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/Basic.lean)
