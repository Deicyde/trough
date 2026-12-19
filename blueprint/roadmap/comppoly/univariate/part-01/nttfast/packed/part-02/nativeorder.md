---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.scaleWord, CompPoly.CPolynomial.NTTFast.Packed.Native.Line, CompPoly.CPolynomial.NTTFast.Packed.Native.LineFits, CompPoly.CPolynomial.NTTFast.Packed.Native.lineFits_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.line, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeStep, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeGo, CompPoly.CPolynomial.NTTFast.Packed.Native.interleaveRange, CompPoly.CPolynomial.NTTFast.Packed.Native.naturalLeaves
statement: formalized
proof: formalized
---

# Parallel natural-order output for the packed FFT

`CompPoly.Univariate.NTTFast.Packed.NativeOrder`, in [CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean), by Gregor Mitscha-Baude.

> The sixteen task leaves of the packed FFT hold a bit-reversed transform. Each leaf is
> first reversed locally, in parallel. Natural order is then a sixteen-way interleave of
> the reversed leaves, which parallel tasks compute as cache-line `16 × 16` transposes.
> The task outputs are packed buffers, so joining them is a byte copy.

`CompPoly.CPolynomial.NTTFast.Packed.Native.scaleWord` (definition, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L28))

> Apply the optional inverse normalization to one Montgomery word.

```lean
def scaleWord (p : ℕ) [Mont32Field p] (factor : UInt32) (scale : Bool) (x : UInt32) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Line` (structure, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L32))

> Sixteen consecutive words of one buffer.

```lean
structure Line where
  w0 : UInt32
  w1 : UInt32
  w2 : UInt32
  w3 : UInt32
  w4 : UInt32
  w5 : UInt32
  w6 : UInt32
  w7 : UInt32
  w8 : UInt32
  w9 : UInt32
  w10 : UInt32
  w11 : UInt32
  w12 : UInt32
  w13 : UInt32
  w14 : UInt32
  w15 : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.LineFits` (abbreviation, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L51))

> Words `q, …, q + 15` fit in `b`, checked on machine words.

```lean
abbrev LineFits (b : ByteArray) (q : USize) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lineFits_toNat` (theorem, [line 53](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L53))

```lean
theorem lineFits_toNat {b : ByteArray} {q : USize} (h : LineFits b q) (k : Nat) (hk : k < 16) :
    ((q + OfNat.ofNat k) * 4).toNat = 4 * (q.toNat + k) ∧ 4 * (q.toNat + k) + 4 ≤ b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.line` (definition, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L74))

> Read one aligned line of sixteen words, whose range was checked; inlining removes the
> record.

```lean
def line (b : @& ByteArray) (q : USize) (h : LineFits b q) : Line
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeStep` (definition, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L79))

> Append the transpose of one `16 × 16` tile: word `u` of every stream, for each `u`.
> Reading whole lines first keeps sixteen equally aligned streams from evicting each other.

```lean
def transposeStep (s0 s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12 s13 s14 s15 :
    @& ByteArray) (q : USize) (out : ByteArray) (p : USize) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeGo` (definition, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L86))

> Store `count` transposed tiles, starting at stream word `q` and output word `p`, the end of
> `out`. Each tile first extends `out` by one zero block, which the tile then overwrites while it
> is in cache.

```lean
def transposeGo (s0 s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12 s13 s14 s15 : @& ByteArray) :
    Nat → USize → USize → ByteArray → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.interleaveRange` (definition, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L97))

> Natural-order words `16 * q` up to `16 * (q + 16 * count)` from reversed leaves `r`.
> Output word `16 * j + c` is word `j` of leaf `bitrev₄ c`.

```lean
def interleaveRange (r : @& Array ByteArray) (q count : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.naturalLeaves` (definition, [line 106](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean#L106))

> Natural-order packed words from sixteen locally reversed leaves of `2 ^ (logN - 4)` words,
> `12 ≤ logN`. Sixteen interleave tasks run in parallel; the join copies bytes.

```lean
def naturalLeaves (r : Array ByteArray) (logN : Nat) : ByteArray
```

## Depends on

- [Packed native-storage FFT kernels over 32-bit Montgomery fields](native.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeOrder.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.NativeOrder.json)
