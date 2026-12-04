---
declaration: module
origin: cited
lean: ClassicalMechanics.ConfigurationSpace.pointParticle
statement: formalized
proof: formalized
---

# Configuration space of a point particle

The module `Physlib.ClassicalMechanics.PointParticle.ConfigurationSpace`, [Physlib/ClassicalMechanics/PointParticle/ConfigurationSpace.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/ConfigurationSpace.lean): 1 declaration, 1 with a docstring.

> The position of an unconstrained point particle in `d` dimensions is a point of `Space d`.

## i. Overview

> The standard smooth manifold structure on physical space supplies the charts for the
> particle's configuration space.

## ii. Key results

> - `ConfigurationSpace.pointParticle` bundles `Space d` as a smooth manifold without boundary.

## iv. References

> * See `Physlib.ClassicalMechanics.ConfigurationSpace.Basic` for the general definition.

## A. Point-particle configurations

**`ClassicalMechanics.ConfigurationSpace.pointParticle`**, a def, [line 46](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/ConfigurationSpace.lean#L46).

> The configuration space of an unconstrained point particle in
> `d`-dimensional Euclidean space.

```lean
noncomputable def ConfigurationSpace.pointParticle (d : ℕ) :
    ConfigurationSpace (𝓡 d)
```

## Depends on

- [Configuration spaces](../configurationspace/basic.md)
- [Space](../../spaceandtime/space/part-01/basic.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/ConfigurationSpace.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/ConfigurationSpace.lean)
