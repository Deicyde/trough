---
declaration: module
origin: cited
lean: ClassicalMechanics.ChargedParticle, ClassicalMechanics.ChargedParticle.mass_ne_zero, ClassicalMechanics.ChargedParticle.mass_nonneg, ClassicalMechanics.ChargedParticle.chargeConjugate, ClassicalMechanics.ChargedParticle.chargeConjugate_mass, ClassicalMechanics.ChargedParticle.chargeConjugate_charge, ClassicalMechanics.ChargedParticle.chargeConjugate_chargeConjugate
statement: formalized
proof: formalized
---

# Charged particles

The module `PhyslibAlpha.ClassicalMechanics.ChargedParticle.Basic`, [PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean): 7 declarations, 7 with a docstring.

> The mass and the charge of a charged particle.

## i. Overview

> A charged particle is specified here by its mass and its charge. The charge carries its sign, so
> that an electron has negative charge. A vanishing charge is allowed, since a neutral particle in
> electric and magnetic fields is then the special case of free motion. Free motion in one dimension
> is treated separately in `ClassicalMechanics.FreeParticle`.
>
> The structure contains neither a position nor a velocity. The motion of the particle is a path in
> space that satisfies the equation of motion in
> `PhyslibAlpha.ClassicalMechanics.ChargedParticle.EquationOfMotion`. The same particle can
> therefore be considered on different trajectories and in different fields. This differs from
> `ClassicalMechanics.ReferenceFrame.Particle`, which has a mass and a position as a function of
> time, but no charge.
>
> Mass and charge are real numbers in a coherent system of units.

## ii. Key results

> - `ChargedParticle` : A particle, given by its mass and its charge.
> - `ChargedParticle.chargeConjugate` : The particle with the same mass and the opposite charge.

## iv. References

> * None.

## A. The input data

**`ClassicalMechanics.ChargedParticle`**, a structure, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L59).

> A charged particle, given by its mass and its signed charge in a coherent system of units. The
> charge may be zero.

```lean
structure ChargedParticle where
  /-- The mass of the particle, which is the rest mass if the motion is relativistic. -/
  mass : ℝ
  /-- The charge of the particle, including its sign. -/
  charge : ℝ
  /-- The mass of the particle is positive. -/
  mass_pos : 0 < mass
```

**`ClassicalMechanics.ChargedParticle.mass_ne_zero`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L73).

> The mass of the particle is not zero.

```lean
lemma mass_ne_zero : S.mass ≠ 0
```

**`ClassicalMechanics.ChargedParticle.mass_nonneg`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L77).

> The mass of the particle is not negative.

```lean
lemma mass_nonneg : 0 ≤ S.mass
```

## B. Reversal of the charge

**`ClassicalMechanics.ChargedParticle.chargeConjugate`**, a def, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L87).

> The charge conjugate, the particle with the same mass and the opposite charge. For the electron
> this has the mass and the charge of the positron.

```lean
def chargeConjugate : ChargedParticle
```

**`ClassicalMechanics.ChargedParticle.chargeConjugate_mass`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L94).

> Reversal of the charge does not change the mass.

```lean
lemma chargeConjugate_mass : S.chargeConjugate.mass = S.mass
```

**`ClassicalMechanics.ChargedParticle.chargeConjugate_charge`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L98).

> Reversal of the charge changes the sign of the charge.

```lean
lemma chargeConjugate_charge : S.chargeConjugate.charge = -S.charge
```

**`ClassicalMechanics.ChargedParticle.chargeConjugate_chargeConjugate`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean#L102).

> Reversal of the charge twice gives the original particle.

```lean
lemma chargeConjugate_chargeConjugate : S.chargeConjugate.chargeConjugate = S
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Basic.lean)
