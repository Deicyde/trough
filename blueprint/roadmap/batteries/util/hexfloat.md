---
catalog: module
lean: Batteries.HexFloat.parse, Batteries.HexFloat.toBits, Batteries.HexFloat.bits64, Batteries.HexFloat.bits32
statement: formalized
proof: formalized
---

# Hexadecimal float literals

`Batteries.Util.HexFloat`, in [Batteries/Util/HexFloat.lean](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Util/HexFloat.lean).

> `hexf!"0x1.62e42ffp-13"` elaborates to `Float.ofBits n` for the exact binary64 value written in
> C99 hexadecimal notation, and `hexf32!"..."` to `Float32.ofBits n`. A literal that is not exactly
> representable is an error. This keeps the constants of ported C code readable and checkable
> against the original.
>
> Underscores are not allowed, and the exponent is decimal, as in C. A literal without a `p`
> exponent has exponent `0`.

`Batteries.HexFloat.parse` (definition, [line 28](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Util/HexFloat.lean#L28))

> Parses C99 hexadecimal float notation into `(negative, mantissa, exponent)` such that the
> value is `± mantissa * 2 ^ exponent`.

```lean
def parse (s : String) : Except String (Bool × Nat × Int)
```

`Batteries.HexFloat.toBits` (definition, [line 60](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Util/HexFloat.lean#L60))

> The bits of the IEEE value `± m * 2 ^ e` in a format with `p` significand bits (including the
> hidden bit) and minimum normal exponent `emin`, provided it is exactly representable.

```lean
def toBits (p : Nat) (emin emax : Int) (neg : Bool) (m : Nat) (e : Int) : Except String Nat
```

`Batteries.HexFloat.bits64` (definition, [line 86](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Util/HexFloat.lean#L86))

> The bits of the binary64 value written in C99 hexadecimal notation, if it is exact.

```lean
def bits64 (s : String) : Except String UInt64
```

`Batteries.HexFloat.bits32` (definition, [line 91](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Util/HexFloat.lean#L91))

> The bits of the binary32 value written in C99 hexadecimal notation, if it is exact.

```lean
def bits32 (s : String) : Except String UInt32
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Util/HexFloat.lean at 208461cb](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Util/HexFloat.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Util.HexFloat.json)
