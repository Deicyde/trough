---
catalog: module
lean: RatCast, Rat.cast
statement: formalized
proof: formalized
---

# RatCast

`Batteries.Classes.RatCast`, in [Batteries/Classes/RatCast.lean](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Classes/RatCast.lean), by Robert Lewis, Leonardo de Moura, Johannes Hölzl, Mario Carneiro, Gabriel Ebner.

`RatCast` (class, [line 11](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Classes/RatCast.lean#L11))

> Type class for the canonical homomorphism `Rat → K`.

```lean
class RatCast (K : Type u) where
  /-- The canonical homomorphism `Rat → K`. -/
  protected ratCast : Rat → K
```

`Rat.cast` (definition, [line 20](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Classes/RatCast.lean#L20))

> Canonical homomorphism from `Rat` to a division ring `K`.
> This is just the bare function in order to aid in creating instances of `DivisionRing`.

```lean
protected def Rat.cast {K : Type u} [RatCast K] : Rat → K
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Classes/RatCast.lean at 647da92a](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Classes/RatCast.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Classes.RatCast.json)
