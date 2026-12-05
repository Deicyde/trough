---
catalog: module
lean: Rat.toFloat, Float.toRat?, Float.toRat0
statement: formalized
proof: formalized
---

# Rational Numbers and Float

`Batteries.Data.Float.Rat`, in [Batteries/Data/Float/Rat.lean](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Float/Rat.lean), by Mario Carneiro.

`Rat.toFloat` (definition, [line 17](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Float/Rat.lean#L17))

> Convert this rational number to a `Float` value.

```lean
protected def toFloat (a : Rat) : Float
```

`Float.toRat?` (definition, [line 20](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Float/Rat.lean#L20))

> Convert this floating point number to a rational value.

```lean
protected def _root_.Float.toRat? (a : Float) : Option Rat
```

`Float.toRat0` (definition, [line 28](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Float/Rat.lean#L28))

> Convert this floating point number to a rational value,
> mapping non-finite values (`inf`, `-inf`, `nan`) to 0.

```lean
protected def _root_.Float.toRat0 (a : Float) : Rat
```

## Depends on

- [Float/Basic](basic.md)

## Sources

- [Batteries/Data/Float/Rat.lean at 647da92a](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Float/Rat.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Float.Rat.json)
