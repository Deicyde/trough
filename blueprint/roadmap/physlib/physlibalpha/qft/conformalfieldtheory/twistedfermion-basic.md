---
declaration: module
origin: cited
lean: ConformalFieldTheory.TwistedFermion, ConformalFieldTheory.TwistedFermion.circumference_ne_zero, ConformalFieldTheory.TwistedFermion.neveuSchwarz, ConformalFieldTheory.TwistedFermion.neveuSchwarz_circumference, ConformalFieldTheory.TwistedFermion.neveuSchwarz_twist, ConformalFieldTheory.TwistedFermion.ramond, ConformalFieldTheory.TwistedFermion.ramond_circumference, ConformalFieldTheory.TwistedFermion.ramond_twist
statement: formalized
proof: formalized
---

# Twisted free Dirac fermion on a circle

The module `PhyslibAlpha.QFT.ConformalFieldTheory.TwistedFermion.Basic`, [PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean): 66 declarations, 51 with a docstring.

> Input data, U(1) boundary holonomy, single-particle massless Dirac Hamiltonian, and chiral
> eigenmode spectrum of a (1+1)-dimensional Dirac fermion on a spatial circle with twisted U(1)
> boundary conditions.

## i. Overview

> A massless complex Dirac fermion on a spatial circle of circumference `L` with twisted U(1)
> boundary condition `ψ(x + L) = -exp(2π i ν) ψ(x)` has a two-component chiral spinor
> wavefunction `ψ : ℝ → Fin 2 → ℂ`. Whereas `Fermion.Dirac` in `Physlib.Relativity.Fermions.Dirac`
> models four-component (3+1)-dimensional Dirac spinors under `SL(2, ℂ)`, a (1+1)-dimensional
> Dirac spinor has two chiral components on which the single-particle massless Dirac Hamiltonian
> acts as `H = c σ₃ p`, built from `SpeedOfLight`, the Pauli matrix `PauliMatrix.σ3`, and
> `QuantumMechanics.OneDimension.momentumOperator` (carrying `Constants.ℏ`).
>
> The boundary monodromy `exp(2π i ν)` defines an element of the global gauge group
> `GlobalGaugeGroup.U1`. Integer shifts `ν ↦ ν + m` (large U(1) gauge transformations, or spectral
> flow) leave this holonomy and the twisted boundary condition invariant. The case `ν = 0` is the
> antiperiodic Neveu-Schwarz sector (`ψ(x + L) = -ψ(x)`), while `ν = 1/2` is the periodic Ramond
> sector (`ψ(x + L) = ψ(x)`).
>
> We prove that the chiral plane-wave spinors `chiralMode` with wavevectors
> `k_m = (2π / L)(m + 1/2 + ν)` (`m ∈ ℤ`) satisfy the twisted boundary condition and are exact
> eigenfunctions of the Dirac Hamiltonian with energies `± ℏ ω_m`, where
> `ω_m = (2π c / L)(m + 1/2 + ν)` and `ℏ ω_m = (h c / L)(m + 1/2 + ν)`. Relative to the filled
> Dirac sea on the open vacuum branch `|ν| < 1/2`, the positive particle and hole excitation
> frequencies are `(2π c / L)(n + 1/2 + ν)` and `(2π c / L)(n + 1/2 - ν)` (`n ∈ ℕ`). The
> fermionic exchange statistics are recorded via `FieldStatistic.fermionic`, and the frequency
> dispersion relation is verified to be dimensionally correct using `WithDim`.

## ii. Key results

> - `TwistedFermion` : input data `(circumference, twist)` for a massless (1+1)-dimensional Dirac
>   fermion on a circle.
> - `TwistedFermion.statistic`, `TwistedFermion.statistic_exchangeSign` : fermionic statistics via
>   `FieldStatistic.fermionic`, giving exchange sign `-1`.
> - `TwistedFermion.holonomy`, `TwistedFermion.holonomy_shiftTwist` : the boundary holonomy in
>   `GlobalGaugeGroup.U1`, invariant under integer spectral-flow shifts.
> - `TwistedFermion.diracHamiltonian` : single-particle massless (1+1)-dimensional Dirac
>   Hamiltonian `c σ₃ p`.
> - `TwistedFermion.chiralMode_satisfiesTwistedBoundaryCondition` : every chiral plane-wave spinor
>   obeys the twisted boundary condition.
> - `TwistedFermion.diracHamiltonian_chiralMode_zero`,
>   `TwistedFermion.diracHamiltonian_chiralMode_one` : exact Dirac Hamiltonian eigenvalue equations
>   for both chiralities.
> - `TwistedFermion.particleFrequency`, `TwistedFermion.holeFrequency`,
>   `TwistedFermion.particleEnergy`, `TwistedFermion.holeEnergy` : positive particle and hole
>   excitations relative to the filled Dirac sea on `|ν| < 1/2`.
> - `TwistedFermion.modeFrequencyRelation_isDimensionallyCorrect` : dimensional correctness of the
>   mode frequency relation `ω = (2π q) c / L`.

## iv. References

> * P. Ginsparg, *Applied Conformal Field Theory*, Les Houches Summer School 1988,
>   Section 6 (https://arxiv.org/pdf/hep-th/9108028#page=71) and Section 7
>   (https://arxiv.org/pdf/hep-th/9108028#page=80). [ref: ginsparg\_1988\_cft]

## A. The twisted fermion on a circle

> We specify a massless (1+1)-dimensional Dirac fermion on a spatial circle by its positive
> circumference and dimensionless U(1) boundary twist parameter, corresponding to the boundary
> condition `ψ(x + L) = -exp(2π i ν) ψ(x)`.

**`ConformalFieldTheory.TwistedFermion`**, a structure, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L107).

> A massless (1+1)-dimensional Dirac fermion on a spatial circle of positive circumference `L`
> with twisted U(1) boundary condition `ψ(x + L) = -exp(2π i ν) ψ(x)`.

```lean
structure TwistedFermion where
  /-- Circumference `L` of the spatial circle. -/
  circumference : ℝ
  /-- Dimensionless U(1) boundary twist parameter `ν`. -/
  twist : ℝ
  /-- Positivity of the circle circumference. -/
  circumference_pos : 0 < circumference
```

**`ConformalFieldTheory.TwistedFermion.circumference_ne_zero`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L120).

```lean
lemma circumference_ne_zero : F.circumference ≠ 0
```

**`ConformalFieldTheory.TwistedFermion.neveuSchwarz`**, a def, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L124).

> The antiperiodic (Neveu-Schwarz) sector with zero boundary twist on a circle of given
> positive circumference.

```lean
def neveuSchwarz (circumference : ℝ) (hL : 0 < circumference) : TwistedFermion
```

**`ConformalFieldTheory.TwistedFermion.neveuSchwarz_circumference`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L130).

```lean
lemma neveuSchwarz_circumference (circumference : ℝ) (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).circumference = circumference
```

**`ConformalFieldTheory.TwistedFermion.neveuSchwarz_twist`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L134).

```lean
lemma neveuSchwarz_twist (circumference : ℝ) (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).twist = 0
```

**`ConformalFieldTheory.TwistedFermion.ramond`**, a def, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L139).

> The periodic (Ramond) sector with half-integer boundary twist (`twist = 1/2`) on a circle of
> given positive circumference.

```lean
def ramond (circumference : ℝ) (hL : 0 < circumference) : TwistedFermion
```

**`ConformalFieldTheory.TwistedFermion.ramond_circumference`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L145).

```lean
lemma ramond_circumference (circumference : ℝ) (hL : 0 < circumference) :
    (ramond circumference hL).circumference = circumference
```

**`ConformalFieldTheory.TwistedFermion.ramond_twist`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L149).

```lean
lemma ramond_twist (circumference : ℝ) (hL : 0 < circumference) :
    (ramond circumference hL).twist = 1 / 2
```

**`ConformalFieldTheory.TwistedFermion.chargeConjugate`**, a def, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L154).

> Charge conjugation of a twisted fermion, negating the boundary twist at fixed
> circumference.

```lean
def chargeConjugate : TwistedFermion
```

**`ConformalFieldTheory.TwistedFermion.chargeConjugate_circumference`**, a lemma, [line 160](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L160).

```lean
lemma chargeConjugate_circumference : F.chargeConjugate.circumference = F.circumference
```

**`ConformalFieldTheory.TwistedFermion.chargeConjugate_twist`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L163).

```lean
lemma chargeConjugate_twist : F.chargeConjugate.twist = -F.twist
```

**`ConformalFieldTheory.TwistedFermion.shiftTwist`**, a def, [line 166](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L166).

> Large U(1) gauge transformation (spectral flow) shifting the boundary twist by an integer.

```lean
def shiftTwist (m : ℤ) : TwistedFermion
```

**`ConformalFieldTheory.TwistedFermion.shiftTwist_circumference`**, a lemma, [line 172](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L172).

```lean
lemma shiftTwist_circumference (m : ℤ) : (F.shiftTwist m).circumference = F.circumference
```

**`ConformalFieldTheory.TwistedFermion.shiftTwist_twist`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L175).

```lean
lemma shiftTwist_twist (m : ℤ) : (F.shiftTwist m).twist = F.twist + m
```

**`ConformalFieldTheory.TwistedFermion.scaleCircumference`**, a def, [line 178](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L178).

> Rescaling the circle circumference by a positive scale factor at fixed boundary twist.

```lean
def scaleCircumference (scale : ℝ) (hscale : 0 < scale) : TwistedFermion
```

**`ConformalFieldTheory.TwistedFermion.scaleCircumference_circumference`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L184).

```lean
lemma scaleCircumference_circumference (scale : ℝ) (hscale : 0 < scale) :
    (F.scaleCircumference scale hscale).circumference = scale * F.circumference
```

**`ConformalFieldTheory.TwistedFermion.scaleCircumference_twist`**, a lemma, [line 188](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L188).

```lean
lemma scaleCircumference_twist (scale : ℝ) (hscale : 0 < scale) :
    (F.scaleCircumference scale hscale).twist = F.twist
```

## B. Fermionic statistics, U(1) holonomy, and twisted boundary conditions

> A twisted Dirac fermion obeys fermionic statistics (`FieldStatistic.fermionic`), which supplies
> the minus sign in its zero-point vacuum energy. Its boundary monodromy `exp(2π i ν)` is a phase
> in `GlobalGaugeGroup.U1`, invariant under integer spectral-flow shifts `ν ↦ ν + m`.

**`ConformalFieldTheory.TwistedFermion.statistic`**, a def, [line 202](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L202).

> The field statistics of the twisted Dirac fermion.

```lean
def statistic : FieldStatistic
```

**`ConformalFieldTheory.TwistedFermion.statistic_exchangeSign`**, a lemma, [line 206](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L206).

> Exchanging two identical twisted Dirac fermion operators gives the fermionic sign `-1`.

```lean
lemma statistic_exchangeSign : FieldStatistic.exchangeSign statistic statistic = -1
```

**`ConformalFieldTheory.TwistedFermion.holonomyPhase`**, a def, [line 211](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L211).

> The complex U(1) phase `exp(2π i ν)` entering the twisted boundary condition, as a unit
> complex number.

```lean
def holonomyPhase : unitary ℂ
```

**`ConformalFieldTheory.TwistedFermion.holonomyPhase_val`**, a lemma, [line 225](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L225).

```lean
lemma holonomyPhase_val :
    (F.holonomyPhase : ℂ) = Complex.exp (2 * Real.pi * I * F.twist)
```

**`ConformalFieldTheory.TwistedFermion.holonomyPhase_neveuSchwarz`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L230).

> The Neveu-Schwarz sector has trivial U(1) holonomy phase `1`.

```lean
lemma holonomyPhase_neveuSchwarz (circumference : ℝ) (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).holonomyPhase = 1
```

**`ConformalFieldTheory.TwistedFermion.holonomyPhase_ramond`**, a lemma, [line 236](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L236).

> The Ramond sector has U(1) holonomy phase `-1`.

```lean
lemma holonomyPhase_ramond (circumference : ℝ) (hL : 0 < circumference) :
    ((ramond circumference hL).holonomyPhase : ℂ) = -1
```

**`ConformalFieldTheory.TwistedFermion.holonomyPhase_chargeConjugate`**, a lemma, [line 246](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L246).

> Charge conjugation inverts the U(1) holonomy phase.

```lean
lemma holonomyPhase_chargeConjugate : F.chargeConjugate.holonomyPhase = F.holonomyPhase⁻¹
```

**`ConformalFieldTheory.TwistedFermion.holonomyPhase_shiftTwist`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L263).

> Shifting the boundary twist by an integer leaves the U(1) holonomy phase unchanged.

```lean
lemma holonomyPhase_shiftTwist (m : ℤ) : (F.shiftTwist m).holonomyPhase = F.holonomyPhase
```

**`ConformalFieldTheory.TwistedFermion.holonomy`**, a def, [line 273](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L273).

> The U(1) boundary holonomy as an element of `GlobalGaugeGroup.U1`.

```lean
def holonomy : GlobalGaugeGroup.U1.toSubgroup
```

**`ConformalFieldTheory.TwistedFermion.holonomy_neveuSchwarz`**, a lemma, [line 278](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L278).

> The Neveu-Schwarz sector has identity holonomy in `GlobalGaugeGroup.U1`.

```lean
lemma holonomy_neveuSchwarz (circumference : ℝ) (hL : 0 < circumference) :
    (neveuSchwarz circumference hL).holonomy = 1
```

**`ConformalFieldTheory.TwistedFermion.holonomy_chargeConjugate`**, a lemma, [line 284](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L284).

> Charge conjugation inverts the U(1) holonomy in `GlobalGaugeGroup.U1`.

```lean
lemma holonomy_chargeConjugate : F.chargeConjugate.holonomy = F.holonomy⁻¹
```

**`ConformalFieldTheory.TwistedFermion.holonomy_shiftTwist`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L289).

> Large U(1) gauge transformations (integer twist shifts) preserve the boundary holonomy.

```lean
lemma holonomy_shiftTwist (m : ℤ) : (F.shiftTwist m).holonomy = F.holonomy
```

**`ConformalFieldTheory.TwistedFermion.SatisfiesTwistedBoundaryCondition`**, a def, [line 295](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L295).

> A two-component Dirac spinor wavefunction on the real line satisfies the twisted U(1)
> boundary condition of the circle if translating by the circumference multiplies it by
> `-exp(2π i ν)`.

```lean
def SatisfiesTwistedBoundaryCondition (ψ : ℝ → Fin 2 → ℂ) : Prop
```

**`ConformalFieldTheory.TwistedFermion.satisfiesTwistedBoundaryCondition_shiftTwist_iff`**, a lemma, [line 299](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L299).

> Shifting the boundary twist by an integer leaves the twisted boundary condition unchanged.

```lean
lemma satisfiesTwistedBoundaryCondition_shiftTwist_iff (m : ℤ) (ψ : ℝ → Fin 2 → ℂ) :
    (F.shiftTwist m).SatisfiesTwistedBoundaryCondition ψ ↔
      F.SatisfiesTwistedBoundaryCondition ψ
```

**`ConformalFieldTheory.TwistedFermion.satisfiesTwistedBoundaryCondition_neveuSchwarz_iff`**, a lemma, [line 306](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L306).

> In the Neveu-Schwarz sector, the twisted boundary condition is antiperiodicity
> `ψ(x + L) = -ψ(x)`.

```lean
lemma satisfiesTwistedBoundaryCondition_neveuSchwarz_iff (circumference : ℝ)
    (hL : 0 < circumference) (ψ : ℝ → Fin 2 → ℂ) :
    (neveuSchwarz circumference hL).SatisfiesTwistedBoundaryCondition ψ ↔
      ∀ x : ℝ, ψ (x + circumference) = -ψ x
```

**`ConformalFieldTheory.TwistedFermion.satisfiesTwistedBoundaryCondition_ramond_iff`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L314).

> In the Ramond sector, the twisted boundary condition is periodicity `ψ(x + L) = ψ(x)`.

```lean
lemma satisfiesTwistedBoundaryCondition_ramond_iff (circumference : ℝ)
    (hL : 0 < circumference) (ψ : ℝ → Fin 2 → ℂ) :
    (ramond circumference hL).SatisfiesTwistedBoundaryCondition ψ ↔
      ∀ x : ℝ, ψ (x + circumference) = ψ x
```

## C. The single-particle Dirac Hamiltonian and chiral eigenmodes

> The single-particle massless (1+1)-dimensional Dirac Hamiltonian is `H = c σ₃ p`, where `c` is
> the speed of light, `σ₃` is the third Pauli matrix (chirality operator), and `p = -i ℏ ∂_x` is
> the one-dimensional momentum operator. Its chiral plane-wave eigenmodes have wavevectors
> `k_m = (2π / L)(m + 1/2 + ν)` for `m ∈ ℤ`, with angular frequencies `ω_m = c k_m` and
> single-particle energies `± ℏ ω_m`.

**`ConformalFieldTheory.TwistedFermion.diracHamiltonian`**, a def, [line 336](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L336).

> The single-particle massless (1+1)-dimensional Dirac Hamiltonian `H = c σ₃ p`, acting on
> two-component chiral spinors via the third Pauli matrix `σ3` and the one-dimensional momentum
> operator `p = -i ℏ ∂_x`.

```lean
def diracHamiltonian (c : SpeedOfLight) (ψ : ℝ → Fin 2 → ℂ) : ℝ → Fin 2 → ℂ
```

**`ConformalFieldTheory.TwistedFermion.modeWavevector`**, a def, [line 341](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L341).

> The `m`-th quantized wavevector `(2π / L)(m + 1/2 + ν)` allowed by the twisted boundary
> condition on the circle.

```lean
def modeWavevector (m : ℤ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.modeFrequency`**, a def, [line 346](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L346).

> The `m`-th signed angular frequency `(2π c / L)(m + 1/2 + ν)` of a chiral mode propagating
> at the given speed of light.

```lean
def modeFrequency (c : SpeedOfLight) (m : ℤ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.modeFrequency_eq`**, a lemma, [line 349](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L349).

```lean
lemma modeFrequency_eq (c : SpeedOfLight) (m : ℤ) :
    F.modeFrequency c m =
      (2 * Real.pi * (c : ℝ) / F.circumference) * ((m : ℝ) + 1 / 2 + F.twist)
```

**`ConformalFieldTheory.TwistedFermion.fundamentalEnergy`**, a def, [line 357](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L357).

> The fundamental energy quantum `h c / L = 2π ℏ c / L` of a massless particle on a circle of
> circumference `L`.

```lean
def fundamentalEnergy (c : SpeedOfLight) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.fundamentalEnergy_pos`**, a lemma, [line 361](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L361).

> The fundamental energy quantum is strictly positive.

```lean
lemma fundamentalEnergy_pos (c : SpeedOfLight) : 0 < F.fundamentalEnergy c
```

**`ConformalFieldTheory.TwistedFermion.fundamentalEnergy_ne_zero`**, a lemma, [line 366](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L366).

> The fundamental energy quantum is nonzero.

```lean
lemma fundamentalEnergy_ne_zero (c : SpeedOfLight) : F.fundamentalEnergy c ≠ 0
```

**`ConformalFieldTheory.TwistedFermion.fundamentalEnergy_eq_two_pi_hbar`**, a lemma, [line 371](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L371).

> Expressed in terms of reduced Planck's constant `ℏ`, the fundamental energy quantum equals
> `2π ℏ c / L`.

```lean
lemma fundamentalEnergy_eq_two_pi_hbar (c : SpeedOfLight) :
    F.fundamentalEnergy c = 2 * Real.pi * (ℏ : ℝ) * (c : ℝ) / F.circumference
```

**`ConformalFieldTheory.TwistedFermion.modeEnergy`**, a def, [line 376](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L376).

> The `m`-th signed single-particle energy `ℏ ω_m` of a right-moving chiral mode.

```lean
def modeEnergy (c : SpeedOfLight) (m : ℤ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.modeEnergy_eq_fundamentalEnergy_mul`**, a lemma, [line 381](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L381).

> Expressed in terms of the fundamental energy quantum `h c / L`, the `m`-th chiral mode energy
> equals `(h c / L)(m + 1/2 + ν)`.

```lean
lemma modeEnergy_eq_fundamentalEnergy_mul (c : SpeedOfLight) (m : ℤ) :
    F.modeEnergy c m = F.fundamentalEnergy c * ((m : ℝ) + 1 / 2 + F.twist)
```

**`ConformalFieldTheory.TwistedFermion.chiralMode`**, a def, [line 388](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L388).

> The chiral plane-wave spinor eigenmode of chirality index `s` (`0` for `σ₃ = +1`, `1` for
> `σ₃ = -1`) and integer mode number `m`.

```lean
def chiralMode (s : Fin 2) (m : ℤ) : ℝ → Fin 2 → ℂ
```

**`ConformalFieldTheory.TwistedFermion.chiralMode_satisfiesTwistedBoundaryCondition`**, a lemma, [line 392](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L392).

> Every chiral plane-wave spinor satisfies the twisted U(1) boundary condition on the circle.

```lean
lemma chiralMode_satisfiesTwistedBoundaryCondition (s : Fin 2) (m : ℤ) :
    F.SatisfiesTwistedBoundaryCondition (F.chiralMode s m)
```

**`ConformalFieldTheory.TwistedFermion.diracHamiltonian_chiralMode`**, a lemma, [line 413](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L413).

> Each chiral plane-wave spinor is an eigenfunction of the massless Dirac Hamiltonian, with
> eigenvalue `+ℏ ω_m` for the upper component (`σ₃ = +1`) and `-ℏ ω_m` for the lower component
> (`σ₃ = -1`).

```lean
lemma diracHamiltonian_chiralMode (c : SpeedOfLight) (s : Fin 2) (m : ℤ) :
    diracHamiltonian c (F.chiralMode s m) =
      fun x => (if s = 0 then (F.modeEnergy c m : ℂ) else -(F.modeEnergy c m : ℂ)) •
        F.chiralMode s m x
```

**`ConformalFieldTheory.TwistedFermion.diracHamiltonian_chiralMode_zero`**, a lemma, [line 469](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L469).

> The upper-component chiral mode (`σ₃ = +1`) is an eigenfunction of the massless Dirac
> Hamiltonian with eigenvalue `+ℏ ω_m`.

```lean
lemma diracHamiltonian_chiralMode_zero (c : SpeedOfLight) (m : ℤ) :
    diracHamiltonian c (F.chiralMode 0 m) =
      fun x => (F.modeEnergy c m : ℂ) • F.chiralMode 0 m x
```

**`ConformalFieldTheory.TwistedFermion.diracHamiltonian_chiralMode_one`**, a lemma, [line 476](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L476).

> The lower-component chiral mode (`σ₃ = -1`) is an eigenfunction of the massless Dirac
> Hamiltonian with eigenvalue `-ℏ ω_m`.

```lean
lemma diracHamiltonian_chiralMode_one (c : SpeedOfLight) (m : ℤ) :
    diracHamiltonian c (F.chiralMode 1 m) =
      fun x => (-(F.modeEnergy c m : ℂ)) • F.chiralMode 1 m x
```

## D. Particle and hole excitations on the vacuum branch

> Relative to the filled Dirac sea on the open vacuum branch `|ν| < 1/2`, the positive-energy
> excitations of the right-moving (`σ₃ = +1`) chirality split into particle modes (`m = n ≥ 0`,
> frequency `(2π c / L)(n + 1/2 + ν)`) and hole modes (`m = -(n + 1) < 0`, frequency
> `(2π c / L)(n + 1/2 - ν)`). For the left-moving (`σ₃ = -1`) chirality the Hamiltonian eigenvalue
> changes sign, exchanging particle and hole branches (`ν ↦ -ν`).

**`ConformalFieldTheory.TwistedFermion.particleFrequency`**, a def, [line 495](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L495).

> The positive particle excitation angular frequency `(2π c / L)(n + 1/2 + ν)` of the
> right-moving chirality at nonnegative mode index `n`.

```lean
def particleFrequency (c : SpeedOfLight) (n : ℕ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.particleFrequency_eq`**, a lemma, [line 499](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L499).

> Closed form for the `n`-th particle excitation angular frequency.

```lean
lemma particleFrequency_eq (c : SpeedOfLight) (n : ℕ) :
    F.particleFrequency c n =
      (2 * Real.pi * (c : ℝ) / F.circumference) * ((n : ℝ) + 1 / 2 + F.twist)
```

**`ConformalFieldTheory.TwistedFermion.particleFrequency_pos`**, a lemma, [line 506](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L506).

> On the open vacuum branch `|ν| < 1/2`, every particle angular frequency is strictly
> positive.

```lean
lemma particleFrequency_pos (c : SpeedOfLight) (hν : |F.twist| < 1 / 2) (n : ℕ) :
    0 < F.particleFrequency c n
```

**`ConformalFieldTheory.TwistedFermion.holeFrequency`**, a def, [line 520](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L520).

> The positive hole excitation angular frequency `(2π c / L)(n + 1/2 - ν)` of the right-moving
> chirality at nonnegative mode index `n`, corresponding to removing a negative-energy Dirac-sea
> state with mode number `m = -(n + 1)`.

```lean
def holeFrequency (c : SpeedOfLight) (n : ℕ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.holeFrequency_eq`**, a lemma, [line 524](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L524).

> Closed form for the `n`-th hole excitation angular frequency.

```lean
lemma holeFrequency_eq (c : SpeedOfLight) (n : ℕ) :
    F.holeFrequency c n =
      (2 * Real.pi * (c : ℝ) / F.circumference) * ((n : ℝ) + 1 / 2 - F.twist)
```

**`ConformalFieldTheory.TwistedFermion.holeFrequency_pos`**, a lemma, [line 532](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L532).

> On the open vacuum branch `|ν| < 1/2`, every hole angular frequency is strictly positive.

```lean
lemma holeFrequency_pos (c : SpeedOfLight) (hν : |F.twist| < 1 / 2) (n : ℕ) :
    0 < F.holeFrequency c n
```

**`ConformalFieldTheory.TwistedFermion.particleFrequency_chargeConjugate`**, a lemma, [line 544](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L544).

> Charge conjugation exchanges particle and hole angular frequencies.

```lean
lemma particleFrequency_chargeConjugate (c : SpeedOfLight) (n : ℕ) :
    F.chargeConjugate.particleFrequency c n = F.holeFrequency c n
```

**`ConformalFieldTheory.TwistedFermion.holeFrequency_chargeConjugate`**, a lemma, [line 550](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L550).

> Charge conjugation exchanges hole and particle angular frequencies.

```lean
lemma holeFrequency_chargeConjugate (c : SpeedOfLight) (n : ℕ) :
    F.chargeConjugate.holeFrequency c n = F.particleFrequency c n
```

**`ConformalFieldTheory.TwistedFermion.particleEnergy`**, a def, [line 556](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L556).

> The positive particle excitation energy `ℏ ω_n^p` at nonnegative mode index `n`.

```lean
def particleEnergy (c : SpeedOfLight) (n : ℕ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.particleEnergy_eq_modeEnergy`**, a lemma, [line 559](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L559).

```lean
lemma particleEnergy_eq_modeEnergy (c : SpeedOfLight) (n : ℕ) :
    F.particleEnergy c n = F.modeEnergy c n
```

**`ConformalFieldTheory.TwistedFermion.particleEnergy_eq_fundamentalEnergy_mul`**, a lemma, [line 564](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L564).

> Expressed in terms of the fundamental energy quantum `h c / L`, the `n`-th particle
> excitation energy is `(h c / L)(n + 1/2 + ν)`.

```lean
lemma particleEnergy_eq_fundamentalEnergy_mul (c : SpeedOfLight) (n : ℕ) :
    F.particleEnergy c n = F.fundamentalEnergy c * ((n : ℝ) + 1 / 2 + F.twist)
```

**`ConformalFieldTheory.TwistedFermion.particleEnergy_pos`**, a lemma, [line 571](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L571).

> On the open vacuum branch `|ν| < 1/2`, every particle excitation energy is strictly
> positive.

```lean
lemma particleEnergy_pos (c : SpeedOfLight) (hν : |F.twist| < 1 / 2) (n : ℕ) :
    0 < F.particleEnergy c n
```

**`ConformalFieldTheory.TwistedFermion.holeEnergy`**, a def, [line 576](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L576).

> The positive hole excitation energy `ℏ ω_n^h` at nonnegative mode index `n`.

```lean
def holeEnergy (c : SpeedOfLight) (n : ℕ) : ℝ
```

**`ConformalFieldTheory.TwistedFermion.holeEnergy_eq_neg_modeEnergy`**, a lemma, [line 579](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L579).

```lean
lemma holeEnergy_eq_neg_modeEnergy (c : SpeedOfLight) (n : ℕ) :
    F.holeEnergy c n = -F.modeEnergy c (-(n : ℤ) - 1)
```

**`ConformalFieldTheory.TwistedFermion.holeEnergy_eq_fundamentalEnergy_mul`**, a lemma, [line 585](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L585).

> Expressed in terms of the fundamental energy quantum `h c / L`, the `n`-th hole excitation
> energy is `(h c / L)(n + 1/2 - ν)`.

```lean
lemma holeEnergy_eq_fundamentalEnergy_mul (c : SpeedOfLight) (n : ℕ) :
    F.holeEnergy c n = F.fundamentalEnergy c * ((n : ℝ) + 1 / 2 - F.twist)
```

**`ConformalFieldTheory.TwistedFermion.holeEnergy_pos`**, a lemma, [line 591](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L591).

> On the open vacuum branch `|ν| < 1/2`, every hole excitation energy is strictly positive.

```lean
lemma holeEnergy_pos (c : SpeedOfLight) (hν : |F.twist| < 1 / 2) (n : ℕ) :
    0 < F.holeEnergy c n
```

## E. Dimensional correctness of the mode frequencies

> Using `WithDim`, we verify that the dispersion relation `ω = (2π q) c / L` connecting the speed
> of light `c` (dimension `L T⁻¹`), the circle circumference `L` (dimension `L`), and an angular
> frequency `ω` (dimension `T⁻¹`) is invariant under every change of units.

**`ConformalFieldTheory.TwistedFermion.ModeFrequencyRelation`**, a def, [line 607](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L607).

> The dispersion relation `ω = (2π q) c / L` for a dimensionless shifted mode number `q`,
> stated on dimension-tagged speed, length, and inverse-time quantities.

```lean
def ModeFrequencyRelation (q : ℝ) (c : WithDim (L𝓭 * T𝓭⁻¹) ℝ) (circumference : WithDim L𝓭 ℝ)
    (frequency : WithDim T𝓭⁻¹ ℝ) : Prop
```

**`ConformalFieldTheory.TwistedFermion.modeFrequencyRelation_isDimensionallyCorrect`**, a lemma, [line 613](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean#L613).

> The mode frequency dispersion relation `ω = (2π q) c / L` is dimensionally correct: it holds
> in one system of units if and only if it holds in every system of units.

```lean
lemma modeFrequencyRelation_isDimensionallyCorrect (q : ℝ) :
    IsDimensionallyCorrect (ModeFrequencyRelation q)
```

## Depends on

- [The global gauge group U(1)](../../../physlib/classicalfieldtheory/gaugetheory/globalgaugegroup-u1.md)
- [Exchange sign for field statistics](../../../physlib/qft/perturbationtheory/part-01/fieldstatistics-exchangesign.md)
- [Momentum operator](../../../physlib/quantummechanics/operators/part-01/onedimension-momentum.md)
- [Physlib.Relativity.PauliMatrices.Basic](../../../physlib/relativity/paulimatrices/basic.md)
- [The Speed of Light](../../../physlib/relativity/speedoflight.md)

## Sources

- [PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion/Basic.lean)
