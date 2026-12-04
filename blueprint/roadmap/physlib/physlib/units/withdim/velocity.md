---
declaration: module
origin: cited
lean: Velocity
statement: formalized
proof: formalized
---

# Velocity

The module `Physlib.Units.WithDim.Velocity`, [Physlib/Units/WithDim/Velocity.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Units/WithDim/Velocity.lean): 1 declaration, 1 with a docstring.

> In this module we define the type `Velocity`, which represents the velocity of a particle
> in `d`-dimensional space, in an arbitrary (but given) set of units.

**`Velocity`**, an abbrev, [line 24](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Units/WithDim/Velocity.lean#L24).

> The velocity of a particle in `d`-dimensional space in an arbitrary, but given, set of units:
> `d` real components carrying the dimension of a length over a time. In `(3+1)d` space time this
> is the `3`-velocity, not the `4`-velocity.

```lean
abbrev Velocity (d : ℕ := 3) : Type
```

## Depends on

- [Physlib.Units.WithDim.Basic](basic.md)

## Sources

- [Physlib/Units/WithDim/Velocity.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Units/WithDim/Velocity.lean)
