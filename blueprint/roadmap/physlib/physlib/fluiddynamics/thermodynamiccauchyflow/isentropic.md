---
declaration: module
origin: cited
lean: FluidDynamics.ThermodynamicCauchyFlow.IsIsentropic
statement: formalized
proof: formalized
---

# Isentropic thermodynamic Cauchy flows

The module `Physlib.FluidDynamics.ThermodynamicCauchyFlow.Isentropic`, [Physlib/FluidDynamics/ThermodynamicCauchyFlow/Isentropic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/FluidDynamics/ThermodynamicCauchyFlow/Isentropic.lean): 1 declaration, 1 with a docstring.

## i. Overview

> This module defines the isentropic predicate for thermodynamic Cauchy flows.

## ii. Key results

> - `ThermodynamicCauchyFlow.IsIsentropic` : A thermodynamic Cauchy flow whose entropy is
>   materially conserved.

## iv. References

> * None.

## A. Thermodynamic-flow predicates

**`FluidDynamics.ThermodynamicCauchyFlow.IsIsentropic`**, a def, [line 46](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/FluidDynamics/ThermodynamicCauchyFlow/Isentropic.lean#L46).

> A thermodynamic flow is isentropic when the entropy is materially conserved along the
> underlying fluid velocity field.

```lean
def IsIsentropic (d : ℕ) (flow : ThermodynamicCauchyFlow d) : Prop
```

## Depends on

- [Kinematic quantities for fluid flows](../fluidflow/kinematics.md)
- [Basic predicates for thermodynamic Cauchy flows](basic.md)

## Sources

- [Physlib/FluidDynamics/ThermodynamicCauchyFlow/Isentropic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/FluidDynamics/ThermodynamicCauchyFlow/Isentropic.lean)
