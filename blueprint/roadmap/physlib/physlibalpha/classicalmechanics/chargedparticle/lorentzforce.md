---
declaration: module
origin: cited
lean: ClassicalMechanics.ChargedParticle.lorentzForce, ClassicalMechanics.ChargedParticle.lorentzForce_chargeConjugate, ClassicalMechanics.ChargedParticle.lorentzForce_neg_neg, ClassicalMechanics.ChargedParticle.inner_lorentzForce_velocity
statement: formalized
proof: formalized
---

# The Lorentz force on a charged particle

The module `PhyslibAlpha.ClassicalMechanics.ChargedParticle.LorentzForce`, [PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean): 4 declarations, 4 with a docstring.

> The force of given electric and magnetic fields on a charged particle and its power.

## i. Overview

> A particle of charge `q` at the position `x` with the velocity `v` experiences the force
> `q (E(t, x) + v ⨯ B(t, x))` in an electric field `E` and a magnetic field `B`, in SI units. The
> fields are prescribed. They need not satisfy Maxwell's equations, and the field that the particle
> itself produces is not included.
>
> The magnetic force is perpendicular to the velocity and does no work. The power delivered to the
> particle is therefore the power `q ⟪E, v⟫` of the electric force, whatever the magnetic field is.

## ii. Key results

> - `ChargedParticle.lorentzForce` : The Lorentz force.
> - `ChargedParticle.inner_lorentzForce_velocity` : The power of the Lorentz force is that of the
>   electric force.

## iv. References

> * A. Beresnyak, NRL Plasma Formulary, Naval Research Laboratory, 2023,
>   [page 19](https://www.nrl.navy.mil/Portals/38/PDF%20Files/NRL_Plasma_Formulary_2023.pdf#page=20),
>   which is page 20 of the PDF, for the Lorentz force in SI units. [ref: beresnyak\_2023]

## A. The Lorentz force

**`ClassicalMechanics.ChargedParticle.lorentzForce`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean#L65).

> The Lorentz force `q (E(t, x) + v ⨯ B(t, x))`, in SI units, of the electric field `E` and the
> magnetic field `B` at the time `t` on a particle of charge `q` at the position `x` with the
> velocity `v`.

```lean
noncomputable def lorentzForce : EuclideanSpace ℝ (Fin 3)
```

**`ClassicalMechanics.ChargedParticle.lorentzForce_chargeConjugate`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean#L70).

> Reversal of the charge reverses the Lorentz force.

```lean
lemma lorentzForce_chargeConjugate :
    S.chargeConjugate.lorentzForce E B t x v = -S.lorentzForce E B t x v
```

**`ClassicalMechanics.ChargedParticle.lorentzForce_neg_neg`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean#L75).

> Reversal of both fields reverses the Lorentz force.

```lean
lemma lorentzForce_neg_neg : S.lorentzForce (-E) (-B) t x v = -S.lorentzForce E B t x v
```

## B. The power of the Lorentz force

**`ClassicalMechanics.ChargedParticle.inner_lorentzForce_velocity`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean#L90).

> The power of the Lorentz force on a particle of charge `q` with the velocity `v` is the power
> `q ⟪E, v⟫` of the force of the electric field `E`, because the magnetic force is perpendicular to
> the velocity.

```lean
lemma inner_lorentzForce_velocity :
    ⟪S.lorentzForce E B t x v, v⟫_ℝ = S.charge * ⟪E t x, v⟫_ℝ
```

## Depends on

- [A. Electromagnetism](../../../physlib/electromagnetism/basic.md)
- [Charged particles](basic.md)

## Proof depends on

- [The cross product on Euclidean vectors in three dimensions](../../../physlib/spaceandtime/space/part-01/crossproduct.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/LorentzForce.lean)
