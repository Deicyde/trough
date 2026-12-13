---
catalog: module
lean: ByteArray.getUInt32LE!, ByteArray.setUInt32LE!, ByteArray.getUInt32LE, ByteArray.ugetUInt32LE, ByteArray.setUInt32LE, ByteArray.usetUInt32LE, ByteArray.get!_eq_getElem!, ByteArray.size_setUInt32LE!, ByteArray.size_usetUInt32LE, ByteArray.getUInt32LE!_setUInt32LE!_self, ByteArray.getElem!_setUInt32LE!_of_outside, ByteArray.getUInt32LE!_setUInt32LE!_of_disjoint
statement: formalized
proof: formalized
---

# Little-endian `UInt32` load/store on `ByteArray` (backport)

`CompPoly.Data.ByteArray.Pack`, in [CompPoly/Data/ByteArray/Pack.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean), by Kim Morrison.

> The little-endian `UInt32` accessors of Lean core's `Init.Data.ByteArray.Pack`, from
> [lean4#14053](https://github.com/leanprover/lean4/pull/14053), using its little-endian names and Lean definitions.
>
> * `getUInt32LE!` / `setUInt32LE!`: `Nat` offset, no proof. All-or-nothing on bounds: a read
>   returns `0` and a write leaves the array unchanged unless the whole four-byte window fits.
>   These are the proof-level specification; the proof-carrying variants below are definitionally
>   equal to them.
> * `getUInt32LE` / `setUInt32LE`: `Nat` offset with an in-bounds proof.
> * `ugetUInt32LE` / `usetUInt32LE`: `USize` offset with an in-bounds proof, for hot loops.
>
> Compiled builds use inline C with portable compiler flags by default. The C reads or writes
> all four bytes with one fixed-size `memcpy` and tells the compiler that the destination is
> exclusive after a store. Compiled tests check the accessors against bytewise operations.
> Build with `lake -R -KpackedWordExterns=false build` to use the bytewise Lean definitions,
> including for `#eval` without a shared library.
>
> Remove the backport and its build option when the selected Lean toolchain provides these
> accessors.

`ByteArray.getUInt32LE!` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L46))

> Reads the little-endian `UInt32` at byte offset `off`, or `0` if `off + 4 > a.size`.

```lean
def getUInt32LE! (a : @& ByteArray) (off : @& Nat) : UInt32
```

`ByteArray.setUInt32LE!` (definition, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L64))

> Writes `v` as a little-endian `UInt32` at byte offset `off`; unchanged if `off + 4 > a.size`.

```lean
def setUInt32LE! (a : ByteArray) (off : @& Nat) (v : UInt32) : ByteArray
```

`ByteArray.getUInt32LE` (definition, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L74))

> Reads the little-endian `UInt32` at byte offset `i`. Requires the window to be in bounds.

```lean
def getUInt32LE (a : @& ByteArray) (i : @& Nat)
    (h : i + 4 ≤ a.size := by get_elem_tactic) : UInt32
```

`ByteArray.ugetUInt32LE` (definition, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L83))

> Reads the little-endian `UInt32` at byte offset `i` (`USize`). Requires the window to be in
> bounds.

```lean
def ugetUInt32LE (a : @& ByteArray) (i : USize)
    (h : i.toNat + 4 ≤ a.size := by get_elem_tactic) : UInt32
```

`ByteArray.setUInt32LE` (definition, [line 95](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L95))

> Writes `v` as a little-endian `UInt32` at byte offset `i`. Requires the window to be in
> bounds.

```lean
def setUInt32LE (a : ByteArray) (i : @& Nat) (v : UInt32)
    (h : i + 4 ≤ a.size := by get_elem_tactic) : ByteArray
```

`ByteArray.usetUInt32LE` (definition, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L107))

> Writes `v` as a little-endian `UInt32` at byte offset `i` (`USize`). Requires the window to
> be in bounds.

```lean
def usetUInt32LE (a : ByteArray) (i : USize) (v : UInt32)
    (h : i.toNat + 4 ≤ a.size := by get_elem_tactic) : ByteArray
```

> ### Lemmas

`ByteArray.get!_eq_getElem!` (theorem, [line 114](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L114))

```lean
theorem get!_eq_getElem! (a : ByteArray) (i : Nat) : a.get! i = a[i]!
```

`ByteArray.size_setUInt32LE!` (theorem, [line 125](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L125))

```lean
theorem size_setUInt32LE! (a : ByteArray) (off : Nat) (v : UInt32) :
    (a.setUInt32LE! off v).size = a.size
```

`ByteArray.size_usetUInt32LE` (theorem, [line 128](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L128))

```lean
theorem size_usetUInt32LE (a : ByteArray) (i : USize) (v : UInt32) (h) :
    (a.usetUInt32LE i v h).size = a.size
```

`ByteArray.getUInt32LE!_setUInt32LE!_self` (theorem, [line 131](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L131))

```lean
theorem getUInt32LE!_setUInt32LE!_self (a : ByteArray) (off : Nat) (v : UInt32)
    (h : off + 4 ≤ a.size) : (a.setUInt32LE! off v).getUInt32LE! off = v
```

`ByteArray.getElem!_setUInt32LE!_of_outside` (theorem, [line 149](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L149))

```lean
theorem getElem!_setUInt32LE!_of_outside (a : ByteArray) (o j : Nat) (v : UInt32)
    (h : j < o ∨ o + 4 ≤ j) : (a.setUInt32LE! o v)[j]! = a[j]!
```

`ByteArray.getUInt32LE!_setUInt32LE!_of_disjoint` (theorem, [line 156](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean#L156))

```lean
theorem getUInt32LE!_setUInt32LE!_of_disjoint (a : ByteArray) (o₁ o₂ : Nat) (v : UInt32)
    (h₂ : o₂ + 4 ≤ a.size) (hd : o₂ + 4 ≤ o₁ ∨ o₁ + 4 ≤ o₂) :
    (a.setUInt32LE! o₁ v).getUInt32LE! o₂ = a.getUInt32LE! o₂
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Data/ByteArray/Pack.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Pack.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Data.ByteArray.Pack.json)
