---
catalog: module
lean: Cslib.BitString, Cslib.BooleanFunction
statement: formalized
proof: formalized
---

# Fixed-length bit strings and Boolean functions

`Cslib.Foundations.Data.BitString`, in [Cslib/Foundations/Data/BitString.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/BitString.lean), by Samuel Schlesinger.

> A bit string is indexed by its coordinates, so selecting or updating one bit uses the usual
> functions on `Fin n → Bool`.

`Cslib.BitString` (abbreviation, [line 22](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/BitString.lean#L22))

> A string of `n` bits, indexed by its coordinates.

```lean
abbrev BitString (n : ℕ) : Type
```

`Cslib.BooleanFunction` (abbreviation, [line 25](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/BitString.lean#L25))

> A Boolean function of `n` input bits.

```lean
abbrev BooleanFunction (n : ℕ) : Type
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Data/BitString.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/BitString.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Data.BitString.json)
