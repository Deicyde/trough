---
declaration: module
origin: cited
lean: LatticeQFT.WilsonLoop.changeBasis, LatticeQFT.WilsonLoop.openChain, LatticeQFT.WilsonLoop.finiteOpenChain, LatticeQFT.WilsonLoop.triangleChangeBasis, LatticeQFT.WilsonLoop.triangleObstruction, LatticeQFT.WilsonLoop.SU2, LatticeQFT.WilsonLoop.xMatrix, LatticeQFT.WilsonLoop.yMatrix
statement: formalized
proof: formalized
---

# Gauge changes on chains and triangle Wilson loops

The module `PhyslibAlpha.LatticeQFT.WilsonLoop`, [PhyslibAlpha/LatticeQFT/WilsonLoop.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean): 17 declarations, 13 with a docstring; 3 private, not shown.

> Changing site bases can trivialize an open chain, but a closed loop can obstruct this.

## i. Overview

> We model links with elements of a group. The link from site i to site j transforms
> as `Wᵢ⁻¹ * Uᵢⱼ * Wⱼ`. A based loop is conjugated, so centrality is independent
> of these choices. In the example the links are spin rotations in `SU(2)`.

## ii. Key results

> - `LatticeQFT.WilsonLoop.finiteOpenChain`: all nearest-neighbor links of an open chain can
>   be made the identity.
> - `LatticeQFT.WilsonLoop.triangleChangeBasis`: the ordered product is conjugated at its base.
> - `LatticeQFT.WilsonLoop.exampleNoScalarGauge`: an exact triangle with no scalar gauge.

## iv. References

> - Celada et al., *Wilson Loop as a Tool to Investigate Chirality-Induced Spin Selectivity:
>   Role of Vibrations and Multiple Channels*, J. Phys. Chem. Lett. 17, 5629–5638 (2026),
>   Eq. (1) and the Wilson Loop Analysis section. [ref: Celada:2026WilsonLoop]

## A. Gauge changes on chains and triangles

**`LatticeQFT.WilsonLoop.changeBasis`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L62).

> Express an oriented link in the new source and target bases.

```lean
def changeBasis (source link target : G) : G
```

**`LatticeQFT.WilsonLoop.openChain`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L71).

> Site bases on an open chain with only nearest-neighbor bonds.
> The statement holds simultaneously at every bond, hence for any finite prefix.

```lean
lemma openChain (u : ℕ → G) :
    ∃ w : ℕ → G, w 0 = 1 ∧ ∀ n, changeBasis (w n) (u n) (w (n + 1)) = 1
```

**`LatticeQFT.WilsonLoop.finiteOpenChain`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L79).

> The finite-chain form: N bonds connect N + 1 consecutively numbered sites.

```lean
lemma finiteOpenChain {N : ℕ} (u : Fin N → G) :
    ∃ w : Fin (N + 1) → G, w 0 = 1 ∧
      ∀ j : Fin N, changeBasis (w j.castSucc) (u j) (w j.succ) = 1
```

**`LatticeQFT.WilsonLoop.triangleChangeBasis`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L89).

> An ordered triangle loop transforms by conjugation at its base vertex.

```lean
lemma triangleChangeBasis (a b c u v w : G) :
    changeBasis a u b * changeBasis b v c * changeBasis c w a =
      a⁻¹ * (u * v * w) * a
```

**`LatticeQFT.WilsonLoop.triangleObstruction`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L105).

> A noncentral loop prevents making all three links central by site rotations.
> Scalar spin matrices are central, so this also obstructs making every bond spin-independent.

```lean
lemma triangleObstruction (u v w : G) (h : u * v * w ∉ Subgroup.center G)
    (a b c : G) :
    ¬ (changeBasis a u b ∈ Subgroup.center G ∧
      changeBasis b v c ∈ Subgroup.center G ∧ changeBasis c w a ∈ Subgroup.center G)
```

## B. An exact SU(2) triangle

**`LatticeQFT.WilsonLoop.SU2`**, an abbrev, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L119).

> Spin rotations in two complex dimensions.

```lean
abbrev SU2
```

**`LatticeQFT.WilsonLoop.xMatrix`**, a def, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L122).

> i times Pauli X.

```lean
noncomputable def xMatrix : Matrix (Fin 2) (Fin 2) ℂ
```

**`LatticeQFT.WilsonLoop.yMatrix`**, a def, [line 126](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L126).

> i times Pauli Y.

```lean
def yMatrix : Matrix (Fin 2) (Fin 2) ℂ
```

**`LatticeQFT.WilsonLoop.loopMatrix`**, a def, [line 130](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L130).

> The diagonal loop matrix for the example.

```lean
noncomputable def loopMatrix : Matrix (Fin 2) (Fin 2) ℂ
```

**`LatticeQFT.WilsonLoop.xMem`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L133).

```lean
lemma xMem : xMatrix ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ
```

**`LatticeQFT.WilsonLoop.yMem`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L141).

```lean
lemma yMem : yMatrix ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ
```

**`LatticeQFT.WilsonLoop.x`**, a def, [line 150](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L150).

> First bond of the triangle.

```lean
noncomputable def x : SU2
```

**`LatticeQFT.WilsonLoop.y`**, a def, [line 153](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L153).

> Second bond of the triangle.

```lean
noncomputable def y : SU2
```

**`LatticeQFT.WilsonLoop.exampleLoop`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L155).

```lean
lemma exampleLoop :
    ((x * y * (1 : SU2)).val : Matrix (Fin 2) (Fin 2) ℂ) = loopMatrix
```

**`LatticeQFT.WilsonLoop.exampleNoncentral`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L163).

```lean
lemma exampleNoncentral : x * y * (1 : SU2) ∉ Subgroup.center SU2
```

**`LatticeQFT.WilsonLoop.exampleObstruction`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L175).

> No local spin bases make all three links central in this example.

```lean
lemma exampleObstruction (a b c : SU2) :
    ¬ (changeBasis a x b ∈ Subgroup.center SU2 ∧
      changeBasis b y c ∈ Subgroup.center SU2 ∧ changeBasis c (1 : SU2) a ∈ Subgroup.center SU2)
```

**`LatticeQFT.WilsonLoop.exampleNoScalarGauge`**, a lemma, [line 192](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean#L192).

> At least one bond remains nonscalar in any choice of local spin bases.

```lean
lemma exampleNoScalarGauge (a b c : SU2) :
    ¬ ((∃ z : ℂ, (changeBasis a x b).val = z • (1 : Matrix (Fin 2) (Fin 2) ℂ)) ∧
       (∃ z : ℂ, (changeBasis b y c).val = z • (1 : Matrix (Fin 2) (Fin 2) ℂ)) ∧
       (∃ z : ℂ, (changeBasis c (1 : SU2) a).val = z • (1 : Matrix (Fin 2) (Fin 2) ℂ)))
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/LatticeQFT/WilsonLoop.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/LatticeQFT/WilsonLoop.lean)
