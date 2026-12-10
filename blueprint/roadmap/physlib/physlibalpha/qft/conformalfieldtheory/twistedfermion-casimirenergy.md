---
declaration: module
origin: cited
lean: ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_eq_neg_half, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_chargeConjugate, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_shiftTwist, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_scaleCircumference, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_eq, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_eq_fundamentalEnergy_mul, ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_neveuSchwarz
statement: formalized
proof: formalized
---

# Casimir energy of a twisted free Dirac fermion on a circle

The module `PhyslibAlpha.QFT.ConformalFieldTheory.TwistedFermion.CasimirEnergy`, [PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean): 27 declarations, 27 with a docstring.

> Hurwitz-zeta regularized Casimir ground-state energy, exact symmetries, and twist-field scaling
> dimension of a massless (1+1)-dimensional Dirac fermion on a spatial circle.

## i. Overview

> Evaluating the analytically continued chiral spectral zeta function `chiralSpectralZeta` (defined
> in `SpectralZeta.lean`) at `s = -1`, weighted by the fermionic zero-point sign from
> `FieldStatistic.exchangeSign` (`-1`) and reduced Planck's constant `Constants.ℏ`, defines the
> chiral Casimir energy `E_ch(c) = -(1/2) ℏ Re ζ_ch(c, -1)`. Because the opposite chirality swaps
> particle and hole branches (`ν ↦ -ν`) and carries the same vacuum energy, the full Dirac Casimir
> energy is `E_Dirac(c) = 2 E_ch(c)`.
>
> For `|ν| ≤ 1/2`, evaluating `ζ(-1, 1/2 ± ν)` gives
> `E_Dirac(c) = (2π ℏ c / L)(-1/12 + ν²) = (h c / L)(-1/12 + ν²)`. This reproduces the standard
> central-charge `c_CFT = 1` Casimir energies `-π ℏ c / (6 L)` in the antiperiodic Neveu-Schwarz
> sector (`ν = 0`) and `π ℏ c / (3 L)` in the periodic Ramond sector (`ν = 1/2`). Subtracting the
> Neveu-Schwarz vacuum energy yields the shift `ΔE_Dirac(c) = (h c / L) ν²`, so the dimensionless
> twist-field scaling dimension `Δ_ν = ΔE_Dirac(c) / (h c / L)` equals `ν²`, independently of the
> circumference, the speed of light, and Planck's constant.

## ii. Key results

> - `TwistedFermion.chiralCasimirEnergy`, `TwistedFermion.chiralCasimirEnergy_eq` : zeta-regularized
>   chiral Casimir energy `(2π ℏ c / L)(-1/24 + ν² / 2)` on `|ν| ≤ 1/2`, with charge-conjugation
>   symmetry, integer spectral-flow periodicity, and inverse-circumference scaling.
> - `TwistedFermion.diracCasimirEnergy`, `TwistedFermion.diracCasimirEnergy_eq` : full Dirac
>   Casimir energy `(2π ℏ c / L)(-1/12 + ν²)` on `|ν| ≤ 1/2`, with Neveu-Schwarz
>   (`-π ℏ c / (6 L)`) and Ramond (`π ℏ c / (3 L)`) special cases.
> - `TwistedFermion.casimirEnergyShift`, `TwistedFermion.casimirEnergyShift_eq` : Casimir energy
>   shift `(h c / L) ν²` relative to the Neveu-Schwarz vacuum.
> - `TwistedFermion.twistScalingDimension`, `TwistedFermion.twistScalingDimension_eq` : the
>   dimensionless twist-field scaling dimension equals `ν²` for every circumference and speed of
>   light.

## iv. References

> * P. Ginsparg, *Applied Conformal Field Theory*, Les Houches Summer School 1988,
>   Section 6 (https://arxiv.org/pdf/hep-th/9108028#page=71) and Section 7
>   (https://arxiv.org/pdf/hep-th/9108028#page=80). [ref: ginsparg\_1988\_cft]

## A. Chiral Casimir energy

> Evaluating the spectral zeta function at `s = -1`, weighted by the fermionic zero-point sign
> from `FieldStatistic.exchangeSign` (`-1`) and reduced Planck's constant `ℏ`, defines the
> symmetrically ordered Casimir ground-state energy `E_ch(c) = -(1/2) ℏ Re ζ_ch(c, -1)` of one
> chiral component.

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L84).

> The Hurwitz-zeta regularized Casimir energy of one chiral component, with zero-point sign
> determined by the fermionic field statistics `FieldStatistic.exchangeSign`:
> `E_ch(c) = -(1/2) ℏ Re ζ_ch(c, -1)`.

```lean
def chiralCasimirEnergy (c : SpeedOfLight) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_eq_neg_half`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L89).

> Expanding the fermionic exchange sign gives `E_ch(c) = -(1/2) ℏ Re ζ_ch(c, -1)`.

```lean
lemma chiralCasimirEnergy_eq_neg_half (c : SpeedOfLight) :
    F.chiralCasimirEnergy c = -(1 / 2) * (ℏ : ℝ) * (F.chiralSpectralZeta c (-1)).re
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_chargeConjugate`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L95).

> The chiral Casimir energy is invariant under charge conjugation.

```lean
lemma chiralCasimirEnergy_chargeConjugate (c : SpeedOfLight) :
    F.chargeConjugate.chiralCasimirEnergy c = F.chiralCasimirEnergy c
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_shiftTwist`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L100).

> The chiral Casimir energy is periodic under integer spectral-flow shifts of the twist.

```lean
lemma chiralCasimirEnergy_shiftTwist (c : SpeedOfLight) (m : ℤ) :
    (F.shiftTwist m).chiralCasimirEnergy c = F.chiralCasimirEnergy c
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_scaleCircumference`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L106).

> Rescaling the circle circumference by a positive scale factor scales the chiral Casimir
> energy by the inverse of that factor.

```lean
lemma chiralCasimirEnergy_scaleCircumference (c : SpeedOfLight) (scale : ℝ) (hscale : 0 < scale) :
    (F.scaleCircumference scale hscale).chiralCasimirEnergy c =
      scale⁻¹ * F.chiralCasimirEnergy c
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_eq`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L121).

> On the vacuum branch `|ν| ≤ 1/2`, the chiral Casimir energy evaluates to
> `(2π ℏ c / L)(-1/24 + ν² / 2)`.

```lean
lemma chiralCasimirEnergy_eq (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.chiralCasimirEnergy c =
      (2 * Real.pi * (ℏ : ℝ) * (c : ℝ) / F.circumference) * (-(1 / 24) + F.twist ^ 2 / 2)
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_eq_fundamentalEnergy_mul`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L161).

> Expressed in terms of the fundamental energy quantum `h c / L`, the chiral Casimir energy on
> `|ν| ≤ 1/2` equals `(h c / L)(-1/24 + ν² / 2)`.

```lean
lemma chiralCasimirEnergy_eq_fundamentalEnergy_mul (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.chiralCasimirEnergy c = F.fundamentalEnergy c * (-(1 / 24) + F.twist ^ 2 / 2)
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_neveuSchwarz`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L167).

> In the Neveu-Schwarz (antiperiodic) sector, one chiral fermion has Casimir energy
> `-π ℏ c / (12 L)`.

```lean
lemma chiralCasimirEnergy_neveuSchwarz (c : SpeedOfLight) (circumference : ℝ)
    (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).chiralCasimirEnergy c =
      -(Real.pi * (ℏ : ℝ) * (c : ℝ) / (12 * circumference))
```

**`ConformalFieldTheory.TwistedFermion.chiralCasimirEnergy_ramond`**, a lemma, [line 178](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L178).

> In the Ramond (periodic) sector, one chiral fermion has Casimir energy `π ℏ c / (6 L)`.

```lean
lemma chiralCasimirEnergy_ramond (c : SpeedOfLight) (circumference : ℝ)
    (hL : 0 < circumference) :
    (ramond circumference hL).chiralCasimirEnergy c =
      Real.pi * (ℏ : ℝ) * (c : ℝ) / (6 * circumference)
```

## B. Dirac Casimir energy

> Combining the right-moving (`σ₃ = +1`) and left-moving (`σ₃ = -1`) chiralities gives the Casimir
> ground-state energy `E_Dirac(c) = 2 E_ch(c)` of the full two-component massless Dirac fermion.

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy`**, a def, [line 199](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L199).

> The Casimir ground-state energy of the full two-component massless Dirac fermion, combining
> both chiralities: `E_Dirac(c) = 2 E_ch(c)`.

```lean
def diracCasimirEnergy (c : SpeedOfLight) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_chargeConjugate`**, a lemma, [line 203](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L203).

> The full Dirac Casimir energy is invariant under charge conjugation.

```lean
lemma diracCasimirEnergy_chargeConjugate (c : SpeedOfLight) :
    F.chargeConjugate.diracCasimirEnergy c = F.diracCasimirEnergy c
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_shiftTwist`**, a lemma, [line 208](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L208).

> The Dirac Casimir energy is periodic under integer spectral-flow shifts of the twist.

```lean
lemma diracCasimirEnergy_shiftTwist (c : SpeedOfLight) (m : ℤ) :
    (F.shiftTwist m).diracCasimirEnergy c = F.diracCasimirEnergy c
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_scaleCircumference`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L214).

> Rescaling the circle circumference by a positive scale factor scales the Dirac Casimir energy
> by the inverse of that factor.

```lean
lemma diracCasimirEnergy_scaleCircumference (c : SpeedOfLight) (scale : ℝ) (hscale : 0 < scale) :
    (F.scaleCircumference scale hscale).diracCasimirEnergy c =
      scale⁻¹ * F.diracCasimirEnergy c
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_eq`**, a lemma, [line 222](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L222).

> On the vacuum branch `|ν| ≤ 1/2`, the full Dirac Casimir energy evaluates to
> `(2π ℏ c / L)(-1/12 + ν²)`.

```lean
lemma diracCasimirEnergy_eq (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.diracCasimirEnergy c =
      (2 * Real.pi * (ℏ : ℝ) * (c : ℝ) / F.circumference) * (-(1 / 12) + F.twist ^ 2)
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_eq_fundamentalEnergy_mul`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L230).

> Expressed in terms of the fundamental energy quantum `h c / L`, the Dirac Casimir energy on
> `|ν| ≤ 1/2` equals `(h c / L)(-1/12 + ν²)`.

```lean
lemma diracCasimirEnergy_eq_fundamentalEnergy_mul (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.diracCasimirEnergy c = F.fundamentalEnergy c * (-(1 / 12) + F.twist ^ 2)
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_neveuSchwarz`**, a lemma, [line 236](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L236).

> In the Neveu-Schwarz (antiperiodic) sector, the massless Dirac fermion (central charge `1`)
> has Casimir energy `-π ℏ c / (6 L)`.

```lean
lemma diracCasimirEnergy_neveuSchwarz (c : SpeedOfLight) (circumference : ℝ)
    (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).diracCasimirEnergy c =
      -(Real.pi * (ℏ : ℝ) * (c : ℝ) / (6 * circumference))
```

**`ConformalFieldTheory.TwistedFermion.diracCasimirEnergy_ramond`**, a lemma, [line 245](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L245).

> In the Ramond (periodic) sector, the massless Dirac fermion has Casimir energy
> `π ℏ c / (3 L)`.

```lean
lemma diracCasimirEnergy_ramond (c : SpeedOfLight) (circumference : ℝ)
    (hL : 0 < circumference) :
    (ramond circumference hL).diracCasimirEnergy c =
      Real.pi * (ℏ : ℝ) * (c : ℝ) / (3 * circumference)
```

## C. Twist-field Casimir energy shift and scaling dimension

> Subtracting the untwisted Neveu-Schwarz vacuum energy isolates the energy cost of the boundary
> twist. Dividing by the fundamental energy quantum `h c / L = 2π ℏ c / L` yields the
> dimensionless U(1) twist-field scaling dimension `Δ_ν = ν²`, independent of the circle
> circumference, the speed of light, and Planck's constant.

**`ConformalFieldTheory.TwistedFermion.casimirEnergyShift`**, a def, [line 265](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L265).

> The Dirac Casimir energy shift relative to the untwisted Neveu-Schwarz vacuum on the same
> circle.

```lean
def casimirEnergyShift (c : SpeedOfLight) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.casimirEnergyShift_chargeConjugate`**, a lemma, [line 270](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L270).

> The Casimir energy shift is invariant under charge conjugation.

```lean
lemma casimirEnergyShift_chargeConjugate (c : SpeedOfLight) :
    F.chargeConjugate.casimirEnergyShift c = F.casimirEnergyShift c
```

**`ConformalFieldTheory.TwistedFermion.casimirEnergyShift_shiftTwist`**, a lemma, [line 275](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L275).

> The Casimir energy shift is periodic under integer spectral-flow shifts of the twist.

```lean
lemma casimirEnergyShift_shiftTwist (c : SpeedOfLight) (m : ℤ) :
    (F.shiftTwist m).casimirEnergyShift c = F.casimirEnergyShift c
```

**`ConformalFieldTheory.TwistedFermion.casimirEnergyShift_scaleCircumference`**, a lemma, [line 281](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L281).

> Rescaling the circle circumference by a positive scale factor scales the Casimir energy shift
> by the inverse of that factor.

```lean
lemma casimirEnergyShift_scaleCircumference (c : SpeedOfLight) (scale : ℝ) (hscale : 0 < scale) :
    (F.scaleCircumference scale hscale).casimirEnergyShift c =
      scale⁻¹ * F.casimirEnergyShift c
```

**`ConformalFieldTheory.TwistedFermion.casimirEnergyShift_eq`**, a lemma, [line 293](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L293).

> On the vacuum branch `|ν| ≤ 1/2`, the Dirac Casimir energy shift relative to the
> Neveu-Schwarz vacuum is `(2π ℏ c / L) ν²`.

```lean
lemma casimirEnergyShift_eq (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.casimirEnergyShift c =
      (2 * Real.pi * (ℏ : ℝ) * (c : ℝ) / F.circumference) * F.twist ^ 2
```

**`ConformalFieldTheory.TwistedFermion.casimirEnergyShift_eq_fundamentalEnergy_mul`**, a lemma, [line 301](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L301).

> Expressed in terms of the fundamental energy quantum `h c / L`, the Casimir energy shift on
> `|ν| ≤ 1/2` equals `(h c / L) ν²`.

```lean
lemma casimirEnergyShift_eq_fundamentalEnergy_mul (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.casimirEnergyShift c = F.fundamentalEnergy c * F.twist ^ 2
```

**`ConformalFieldTheory.TwistedFermion.twistScalingDimension`**, a def, [line 307](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L307).

> The dimensionless U(1) twist-field scaling dimension extracted from the Casimir energy shift
> via the state-operator correspondence: `Δ_ν = ΔE_Dirac(c) / (h c / L)`.

```lean
def twistScalingDimension (c : SpeedOfLight) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.twistScalingDimension_eq`**, a lemma, [line 312](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L312).

> On the vacuum branch `|ν| ≤ 1/2`, the dimensionless twist-field scaling dimension equals
> `ν²`, independent of the circle circumference, the speed of light, and Planck's constant.

```lean
lemma twistScalingDimension_eq (c : SpeedOfLight) (hν : |F.twist| ≤ 1 / 2) :
    F.twistScalingDimension c = F.twist ^ 2
```

**`ConformalFieldTheory.TwistedFermion.twistScalingDimension_neveuSchwarz`**, a lemma, [line 318](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L318).

> The Neveu-Schwarz vacuum has twist-field scaling dimension `0`.

```lean
lemma twistScalingDimension_neveuSchwarz (c : SpeedOfLight) (circumference : ℝ)
    (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).twistScalingDimension c = 0
```

**`ConformalFieldTheory.TwistedFermion.twistScalingDimension_ramond`**, a lemma, [line 329](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean#L329).

> The Ramond twist field (`ν = 1/2`) has scaling dimension `1/4` (sum of holomorphic and
> antiholomorphic weights `1/8 + 1/8`).

```lean
lemma twistScalingDimension_ramond (c : SpeedOfLight) (circumference : ℝ)
    (hL : 0 < circumference) :
    (ramond circumference hL).twistScalingDimension c = 1 / 4
```

## Depends on

- [Spectral zeta function of a twisted free Dirac fermion on a circle](twistedfermion-spectralzeta.md)

## Sources

- [PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/CasimirEnergy.lean)
