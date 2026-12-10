---
declaration: module
origin: cited
lean: FluidDynamics.CauchyFlow.IsNewtonian
statement: formalized
proof: formalized
---

# Newtonian stress law for Cauchy flows

The module `Physlib.FluidDynamics.CauchyFlow.Newtonian`, [Physlib/FluidDynamics/CauchyFlow/Newtonian.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/FluidDynamics/CauchyFlow/Newtonian.lean): 1 declaration, 1 with a docstring.

## i. Overview

> This module defines the Newtonian constitutive stress law for `CauchyFlow`.

## ii. Key results

> - `CauchyFlow.IsNewtonian` : Predicate saying the Cauchy stress has Newtonian constitutive form.

## iv. References

> * None.

## A. Newtonian Cauchy flows

**`FluidDynamics.CauchyFlow.IsNewtonian`**, a def, [line 44](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/FluidDynamics/CauchyFlow/Newtonian.lean#L44).

> A Cauchy flow is Newtonian when its stress tensor has the Newtonian constitutive form.

```lean
def IsNewtonian
    (d : ℕ) (flow : CauchyFlow d)
    (pressure shearViscosity secondViscosity : ScalarField d) : Prop
```

## Depends on

- [Basic API for Cauchy flows](basic.md)
- [Newtonian stress tensors for fluid flows](../fluidflow/newtonian.md)

## Sources

- [Physlib/FluidDynamics/CauchyFlow/Newtonian.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/FluidDynamics/CauchyFlow/Newtonian.lean)
