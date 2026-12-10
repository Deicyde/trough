---
declaration: module
origin: cited
lean: ConformalFieldTheory.TwistedFermion.chiralSpectralZeta, ConformalFieldTheory.TwistedFermion.hasSum_chiralSpectralZeta, ConformalFieldTheory.TwistedFermion.chiralSpectralZeta_neg_one, ConformalFieldTheory.TwistedFermion.chiralSpectralZeta_chargeConjugate, ConformalFieldTheory.TwistedFermion.chiralSpectralZeta_shiftTwist
statement: formalized
proof: formalized
---

# Spectral zeta function of a twisted free Dirac fermion on a circle

The module `PhyslibAlpha.QFT.ConformalFieldTheory.TwistedFermion.SpectralZeta`, [PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean): 5 declarations, 5 with a docstring.

> The analytically continued spectral zeta function of one chiral component of a massless
> (1+1)-dimensional Dirac fermion on a spatial circle with twisted U(1) boundary conditions.

## i. Overview

> On the open vacuum branch `|ν| < 1/2`, the positive particle and hole angular frequencies of one
> chiral component of a `TwistedFermion` on a circle of circumference `L` are
> `ω_n^p = (2π c / L)(n + 1/2 + ν)` and `ω_n^h = (2π c / L)(n + 1/2 - ν)` for `n ∈ ℕ`. Their
> spectral zeta function is defined via the Hurwitz zeta function as
>
>   `ζ_ch(c, s) = (L / (2π c))^s [ζ(s, 1/2 + ν) + ζ(s, 1/2 - ν)]`.
>
> In the half-plane `Re(s) > 1`, this agrees with the convergent mode sum
> `∑_n [(ω_n^p)^{-s} + (ω_n^h)^{-s}]` (`hasSum_chiralSpectralZeta`). It is invariant under charge
> conjugation (`ν ↦ -ν`) and periodic under integer spectral-flow shifts (`ν ↦ ν + m`), and its
> analytic continuation to `s = -1` defines the zeta-regularized Casimir energy in
> `CasimirEnergy.lean`.

## ii. Key results

> - `TwistedFermion.chiralSpectralZeta` : analytically continued spectral zeta function of one
>   chiral component.
> - `TwistedFermion.hasSum_chiralSpectralZeta` : for `|ν| < 1/2` and `Re(s) > 1`, the mode
>   frequency sum `∑_n [(ω_n^p)^{-s} + (ω_n^h)^{-s}]` converges to `chiralSpectralZeta`.
> - `TwistedFermion.chiralSpectralZeta_neg_one` : prefactor simplification at `s = -1`.
> - `TwistedFermion.chiralSpectralZeta_chargeConjugate`,
>   `TwistedFermion.chiralSpectralZeta_shiftTwist` : charge-conjugation symmetry and integer
>   spectral-flow periodicity.

## iv. References

> * P. Ginsparg, *Applied Conformal Field Theory*, Les Houches Summer School 1988,
>   Section 6 (https://arxiv.org/pdf/hep-th/9108028#page=71) and Section 7
>   (https://arxiv.org/pdf/hep-th/9108028#page=80). [ref: ginsparg\_1988\_cft]

## A. The chiral spectral zeta function

**`ConformalFieldTheory.TwistedFermion.chiralSpectralZeta`**, a def, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean#L77).

> The analytically continued spectral zeta function of a single chiral component evaluated at
> the given speed of light and complex spectral exponent `s`:
> `ζ_ch(c, s) = (L / (2π c))^s [ζ(s, 1/2 + ν) + ζ(s, 1/2 - ν)]`.

```lean
def chiralSpectralZeta (c : SpeedOfLight) (s : ℂ) : ℂ
```

## B. Convergence to the mode frequency sum

**`ConformalFieldTheory.TwistedFermion.hasSum_chiralSpectralZeta`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean#L91).

> On the open vacuum branch `|ν| < 1/2` and in the convergence half-plane `Re(s) > 1`, the sum
> of inverse `s`-th powers of the particle and hole angular frequencies converges to the chiral
> spectral zeta function.

```lean
lemma hasSum_chiralSpectralZeta (c : SpeedOfLight) (hν : |F.twist| < 1 / 2) {s : ℂ}
    (hs : 1 < s.re) :
    HasSum (fun n : ℕ =>
        ((F.particleFrequency c n : ℝ) : ℂ) ^ (-s) + ((F.holeFrequency c n : ℝ) : ℂ) ^ (-s))
      (F.chiralSpectralZeta c s)
```

## C. Evaluation at s = -1 and symmetries

**`ConformalFieldTheory.TwistedFermion.chiralSpectralZeta_neg_one`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean#L154).

> At spectral exponent `s = -1`, the prefactor of the chiral spectral zeta function simplifies
> to the fundamental circle angular frequency `2π c / L`.

```lean
lemma chiralSpectralZeta_neg_one (c : SpeedOfLight) :
    F.chiralSpectralZeta c (-1) =
      ((2 * Real.pi * (c : ℝ) / F.circumference : ℝ) : ℂ) *
        (HurwitzZeta.hurwitzZeta ((1 / 2 + F.twist : ℝ) : UnitAddCircle) (-1) +
          HurwitzZeta.hurwitzZeta ((1 / 2 - F.twist : ℝ) : UnitAddCircle) (-1))
```

**`ConformalFieldTheory.TwistedFermion.chiralSpectralZeta_chargeConjugate`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean#L163).

> The chiral spectral zeta function is invariant under charge conjugation, which exchanges
> particle and hole sectors.

```lean
lemma chiralSpectralZeta_chargeConjugate (c : SpeedOfLight) (s : ℂ) :
    F.chargeConjugate.chiralSpectralZeta c s = F.chiralSpectralZeta c s
```

**`ConformalFieldTheory.TwistedFermion.chiralSpectralZeta_shiftTwist`**, a lemma, [line 172](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean#L172).

> The chiral spectral zeta function is periodic under integer spectral-flow shifts of the
> boundary twist.

```lean
lemma chiralSpectralZeta_shiftTwist (c : SpeedOfLight) (m : ℤ) (s : ℂ) :
    (F.shiftTwist m).chiralSpectralZeta c s = F.chiralSpectralZeta c s
```

## Depends on

- [Twisted free Dirac fermion on a circle](twistedfermion-basic.md)

## Sources

- [PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/SpectralZeta.lean)
