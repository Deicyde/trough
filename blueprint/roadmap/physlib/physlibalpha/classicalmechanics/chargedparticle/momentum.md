---
declaration: module
origin: cited
lean: ClassicalMechanics.ChargedParticle.momentum, ClassicalMechanics.ChargedParticle.momentum_chargeConjugate, ClassicalMechanics.ChargedParticle.deriv_momentum
statement: formalized
proof: formalized
---

# The momentum of a charged particle

The module `PhyslibAlpha.ClassicalMechanics.ChargedParticle.Momentum`, [PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean): 3 declarations, 3 with a docstring.

> The nonrelativistic momentum and its rate of change.

## i. Overview

> The nonrelativistic momentum of a particle of mass `m` with velocity `v` is `m v`. Newton's second
> law equates its rate of change to the force. In this form the law also holds for relativistic
> motion, with another relation between momentum and velocity.
>
> This is the kinetic momentum. The canonical momentum of a charged particle contains in addition, in
> SI units, the charge times the vector potential.

## ii. Key results

> - `ChargedParticle.momentum` : The momentum `m v`.
> - `ChargedParticle.deriv_momentum` : The rate of change is the mass times the acceleration.

## iv. References

> * None.

## A. The momentum

**`ClassicalMechanics.ChargedParticle.momentum`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean#L57).

> The nonrelativistic kinetic momentum `m v` of a particle of mass `m` with the velocity `v`.

```lean
noncomputable def momentum (v : EuclideanSpace ℝ (Fin 3)) : EuclideanSpace ℝ (Fin 3)
```

**`ClassicalMechanics.ChargedParticle.momentum_chargeConjugate`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean#L61).

> Reversal of the charge does not change the momentum.

```lean
lemma momentum_chargeConjugate (v : EuclideanSpace ℝ (Fin 3)) :
    S.chargeConjugate.momentum v = S.momentum v
```

## B. The rate of change of the momentum

**`ClassicalMechanics.ChargedParticle.deriv_momentum`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean#L72).

> The rate of change of the momentum of a particle with the velocity `v(t)` is the mass times the
> acceleration.

```lean
lemma deriv_momentum {v : Time → EuclideanSpace ℝ (Fin 3)} (hv : Differentiable ℝ v) (t : Time) :
    ∂ₜ (fun t => S.momentum (v t)) t = S.mass • ∂ₜ v t
```

## Depends on

- [Time Derivatives](../../../physlib/spaceandtime/time/derivatives.md)
- [Charged particles](basic.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Momentum.lean)
