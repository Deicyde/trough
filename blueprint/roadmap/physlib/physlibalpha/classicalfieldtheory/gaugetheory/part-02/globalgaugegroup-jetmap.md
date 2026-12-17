---
declaration: module
origin: cited
lean: GlobalGaugeGroup.taylorSeriesMatrix_mem_jetLieAlgebra, GlobalGaugeGroup.taylorSeriesMatrix_rightLogDeriv, GlobalGaugeGroup.gaugeJetAt, GlobalGaugeGroup.gaugeJetAt_val, GlobalGaugeGroup.gaugeJetAt_inv_val, GlobalGaugeGroup.evalGaugeJet_gaugeJetAt, GlobalGaugeGroup.maurerCartan_gaugeJetAt, GlobalGaugeGroup.evalLie_maurerCartan_gaugeJetAt
statement: formalized
proof: formalized
---

# Jets of smooth gauge transformations and connections

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.JetMap`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean): 16 declarations, 13 with a docstring.

> Taking Taylor series at a point sends smooth gauge transformations to gauge jets and smooth
> connections to Lie algebra jets.

## i. Overview

> Jets are formal power series in the four spacetime coordinates, so this file works on
> `SpaceTime 3`, written `SpaceTime`. Throughout, `x₀` is a base point and `J(f)` is the
> entrywise Taylor series at `x₀` of a smooth matrix-valued function `f`.
>
> Let `U : G.smoothLocalGaugeTransforms 3`. Since Taylor series preserve products, `J(U)` is
> invertible with inverse `J(U⁻¹)`, and its value at the base point is `U x₀ ∈ G`. Its formal
> Maurer–Cartan form `ω_μ(J(U)) = (∂_μ J(U)) J(U)⁻¹` is the Taylor series of the right
> logarithmic derivative `(∂_μ U) U⁻¹`. That derivative takes values in the closed real subspace
> `G.lieAlgebra`, so all its iterated derivatives at `x₀` do too, and `J(U)` is a gauge jet.
> This gives a group homomorphism `GlobalGaugeGroup.gaugeJetAt x₀`.
>
> For a smooth gauge potential `A : G.GaugePotential 3`, write `A_μ` for its value on the
> coordinate basis vector `e_μ`. The Taylor series `J(A_μ)` is a Lie algebra jet,
> `A.jetAt x₀ μ`. The jet of a trivial-bundle connection is the jet of its potential on the
> identity section. Taking jets intertwines the two gauge transformation laws: the jet of
> `U A_μ U⁻¹ − (∂_μ U) U⁻¹` is `J(U) J(A_μ) J(U)⁻¹ − ω_μ(J(U))`. In the physics convention
> `a = −i A`, which is Hermitian when `G` is unitary, the law reads
> `J(a_μ) ↦ J(U) J(a_μ) J(U)⁻¹ + i ω_μ(J(U))`.

## ii. Key results

> - `GlobalGaugeGroup.gaugeJetAt` : the jet at `x₀` of a smooth local gauge transformation,
>   as a group homomorphism into `G.gaugeJetGroup`.
> - `GlobalGaugeGroup.evalGaugeJet_gaugeJetAt` : evaluating the gauge jet at the base point
>   recovers `U x₀`.
> - `GlobalGaugeGroup.maurerCartan_gaugeJetAt` : the Maurer–Cartan form of the gauge jet is the
>   Taylor series of the right logarithmic derivative.
> - `GlobalGaugeGroup.GaugePotential.jetAt` : the Lie algebra jet at `x₀` of a smooth gauge
>   potential in direction `μ`.
> - `GlobalGaugeGroup.GaugePotential.jetAt_smul` : taking jets intertwines the geometric gauge
>   action on potentials with `GlobalGaugeGroup.adjointJ` and `GlobalGaugeGroup.maurerCartan`.
> - `GlobalGaugeGroup.TrivialConnection.jetAt_smul` : the same intertwining law for smooth
>   connections on the trivial bundle.

## iv. References

> * D. Bleecker, *Gauge Theory and Variational Principles*, Addison-Wesley, 1981,
>   Chapter 2, §2.2; Chapter 3, §3.2. [ref: bleecker\_1981]

## A. Smooth gauge transformations to gauge jets

**`GlobalGaugeGroup.taylorSeriesMatrix_mem_jetLieAlgebra`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L82).

> A smooth matrix-valued map on spacetime taking values in the Lie algebra has its Taylor
> series at any point in the Lie algebra jets.

```lean
lemma taylorSeriesMatrix_mem_jetLieAlgebra (x₀ : SpaceTime) {f : SpaceTime → Matrix κ κ ℂ}
    (hf : ContDiff ℝ ∞ f) (hmem : ∀ x, f x ∈ G.lieAlgebra) :
    taylorSeriesMatrix x₀ f ∈ G.jetLieAlgebra
```

**`GlobalGaugeGroup.taylorSeriesMatrix_rightLogDeriv`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L91).

> The Taylor series of the right logarithmic derivative `(∂_μ U) U⁻¹` of a smooth local gauge
> transformation is the formal Maurer–Cartan form `(∂_μ J(U)) J(U)⁻¹` of its Taylor series.

```lean
lemma taylorSeriesMatrix_rightLogDeriv (x₀ : SpaceTime) (U : G.smoothLocalGaugeTransforms 3)
    (μ : Fin 1 ⊕ Fin 3) :
    taylorSeriesMatrix x₀ (fun x => (rightLogDeriv (G.toDifferentiableLocalGaugeTransform 3 U) x
        (Lorentz.Vector.basis μ) : Matrix κ κ ℂ)) =
      (taylorSeriesMatrix x₀ fun x => ((U.1 x).1 : Matrix κ κ ℂ)).map (pderiv μ) *
        taylorSeriesMatrix x₀ fun x => (↑(U.1 x).1⁻¹ : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.gaugeJetAt`**, a def, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L105).

> The jet at a spacetime point of a smooth local gauge transformation, as a
> homomorphism from smooth local gauge transformations to the jet gauge group.

```lean
noncomputable def gaugeJetAt (x₀ : SpaceTime) :
    G.smoothLocalGaugeTransforms 3 →* G.gaugeJetGroup
```

**`GlobalGaugeGroup.gaugeJetAt_val`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L127).

```lean
lemma gaugeJetAt_val (x₀ : SpaceTime) (U : G.smoothLocalGaugeTransforms 3) :
    ((G.gaugeJetAt x₀ U).1 : Matrix κ κ SpaceTimeAlgebra) =
      taylorSeriesMatrix x₀ fun x => ((U.1 x).1 : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.gaugeJetAt_inv_val`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L132).

```lean
lemma gaugeJetAt_inv_val (x₀ : SpaceTime) (U : G.smoothLocalGaugeTransforms 3) :
    (↑(G.gaugeJetAt x₀ U).1⁻¹ : Matrix κ κ SpaceTimeAlgebra) =
      taylorSeriesMatrix x₀ fun x => (↑(U.1 x).1⁻¹ : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.evalGaugeJet_gaugeJetAt`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L139).

> Evaluating the jet of a smooth local gauge transformation at the base point recovers
> its value at that point.

```lean
lemma evalGaugeJet_gaugeJetAt (x₀ : SpaceTime) (U : G.smoothLocalGaugeTransforms 3) :
    G.evalGaugeJet (G.gaugeJetAt x₀ U) = U.1 x₀
```

**`GlobalGaugeGroup.maurerCartan_gaugeJetAt`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L145).

> The Maurer–Cartan form of the jet of a smooth local gauge transformation is the
> Taylor series of its right logarithmic derivative.

```lean
lemma maurerCartan_gaugeJetAt (x₀ : SpaceTime) (U : G.smoothLocalGaugeTransforms 3)
    (μ : Fin 1 ⊕ Fin 3) :
    (G.maurerCartan (G.gaugeJetAt x₀ U) μ : Matrix κ κ SpaceTimeAlgebra) =
      taylorSeriesMatrix x₀ fun x =>
        (rightLogDeriv (G.toDifferentiableLocalGaugeTransform 3 U) x
          (Lorentz.Vector.basis μ) : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.evalLie_maurerCartan_gaugeJetAt`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L155).

> Evaluating the Maurer–Cartan form of the jet of a smooth local gauge transformation
> at the base point recovers its right logarithmic derivative at that point.

```lean
lemma evalLie_maurerCartan_gaugeJetAt (x₀ : SpaceTime) (U : G.smoothLocalGaugeTransforms 3)
    (μ : Fin 1 ⊕ Fin 3) :
    (G.evalLie (G.maurerCartan (G.gaugeJetAt x₀ U) μ) : Matrix κ κ ℂ) =
      (rightLogDeriv (G.toDifferentiableLocalGaugeTransform 3 U) x₀
        (Lorentz.Vector.basis μ) : Matrix κ κ ℂ)
```

## B. Smooth gauge potentials and connections to Lie algebra jets

**`GlobalGaugeGroup.GaugePotential.jetAt`**, a def, [line 172](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L172).

> The Lie algebra jet at a spacetime point of a smooth gauge potential in a coordinate
> direction, obtained by taking the entrywise Taylor series of its component.

```lean
noncomputable def GaugePotential.jetAt (A : G.GaugePotential 3) (x₀ : SpaceTime)
    (μ : Fin 1 ⊕ Fin 3) : G.jetLieSubalgebra
```

**`GlobalGaugeGroup.GaugePotential.jetAt_val`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L179).

```lean
lemma GaugePotential.jetAt_val (A : G.GaugePotential 3) (x₀ : SpaceTime) (μ : Fin 1 ⊕ Fin 3) :
    (A.jetAt x₀ μ : Matrix κ κ SpaceTimeAlgebra) =
      taylorSeriesMatrix x₀ fun x => (A.form x (Lorentz.Vector.basis μ) : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.GaugePotential.evalLie_jetAt`**, a lemma, [line 185](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L185).

> Evaluating the jet of a gauge potential at the base point recovers its component at that
> point.

```lean
lemma GaugePotential.evalLie_jetAt (A : G.GaugePotential 3) (x₀ : SpaceTime)
    (μ : Fin 1 ⊕ Fin 3) :
    (G.evalLie (A.jetAt x₀ μ) : Matrix κ κ ℂ) =
      (A.form x₀ (Lorentz.Vector.basis μ) : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.GaugePotential.derivJ_jetAt`**, a lemma, [line 193](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L193).

> Formal differentiation of the jet of a gauge potential matches taking the Taylor series of
> its spacetime derivative.

```lean
lemma GaugePotential.derivJ_jetAt (A : G.GaugePotential 3) (x₀ : SpaceTime)
    (ν μ : Fin 1 ⊕ Fin 3) :
    (G.derivJ ν (A.jetAt x₀ μ) : Matrix κ κ SpaceTimeAlgebra) =
      taylorSeriesMatrix x₀ (∂_ ν fun x => (A.form x (Lorentz.Vector.basis μ) : Matrix κ κ ℂ))
```

**`GlobalGaugeGroup.GaugePotential.jetAt_smul`**, a lemma, [line 201](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L201).

> Taking the jet at a spacetime point intertwines the geometric gauge action on
> potentials with the adjoint action and Maurer–Cartan shift on Lie algebra jets.

```lean
lemma GaugePotential.jetAt_smul (U : G.smoothLocalGaugeTransforms 3) (A : G.GaugePotential 3)
    (x₀ : SpaceTime) (μ : Fin 1 ⊕ Fin 3) :
    (U • A).jetAt x₀ μ =
      G.adjointJ (G.gaugeJetAt x₀ U) (A.jetAt x₀ μ) -
        G.maurerCartan (G.gaugeJetAt x₀ U) μ
```

**`GlobalGaugeGroup.GaugePotential.neg_I_smul_jetAt_smul`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L223).

> In the physics convention `a = −i A`, taking the jet intertwines the gauge action
> with `J(U) a_μ J(U)⁻¹ + i ω_μ(J(U))`.

```lean
lemma GaugePotential.neg_I_smul_jetAt_smul (U : G.smoothLocalGaugeTransforms 3)
    (A : G.GaugePotential 3) (x₀ : SpaceTime) (μ : Fin 1 ⊕ Fin 3) :
    (-Complex.I) • ((U • A).jetAt x₀ μ : Matrix κ κ SpaceTimeAlgebra) =
      ((G.gaugeJetAt x₀ U).1 : Matrix κ κ SpaceTimeAlgebra) *
          ((-Complex.I) • (A.jetAt x₀ μ : Matrix κ κ SpaceTimeAlgebra)) *
          (↑(G.gaugeJetAt x₀ U).1⁻¹ : Matrix κ κ SpaceTimeAlgebra) +
        Complex.I • (G.maurerCartan (G.gaugeJetAt x₀ U) μ : Matrix κ κ SpaceTimeAlgebra)
```

**`GlobalGaugeGroup.TrivialConnection.jetAt`**, a def, [line 235](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L235).

> The Lie algebra jet at a spacetime point of a smooth trivial-bundle connection in a
> coordinate direction, defined via its potential on the identity section.

```lean
noncomputable def TrivialConnection.jetAt (c : G.TrivialConnection 3) (x₀ : SpaceTime)
    (μ : Fin 1 ⊕ Fin 3) : G.jetLieSubalgebra
```

**`GlobalGaugeGroup.TrivialConnection.jetAt_smul`**, a lemma, [line 241](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean#L241).

> Taking the jet at a spacetime point intertwines the gauge action on trivial-bundle
> connections with the adjoint action and Maurer–Cartan shift on Lie algebra jets.

```lean
lemma TrivialConnection.jetAt_smul (U : G.smoothLocalGaugeTransforms 3)
    (c : G.TrivialConnection 3) (x₀ : SpaceTime) (μ : Fin 1 ⊕ Fin 3) :
    (U • c).jetAt x₀ μ =
      G.adjointJ (G.gaugeJetAt x₀ U) (c.jetAt x₀ μ) -
        G.maurerCartan (G.gaugeJetAt x₀ U) μ
```

## Depends on

- [Taylor series of matrix-valued functions on spacetime](../../../../physlib/spaceandtime/spacetime/spacetimealgebra-matrixtaylorseries.md)
- [Connections on the trivial gauge bundle](globalgaugegroup-connection.md)
- [The jet operations of a global gauge group](globalgaugegroup-jetoperations.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/JetMap.lean)
