---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.cosetTable, CompPoly.CPolynomial.NTTFast.Packed.LdePlan, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.ofDomain, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.logH, CompPoly.CPolynomial.NTTFast.Packed.Native.mul16, CompPoly.CPolynomial.NTTFast.Packed.Native.mul16Loop, CompPoly.CPolynomial.NTTFast.Packed.Native.mulWords, CompPoly.CPolynomial.NTTFast.Packed.Native.tileStrided, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeRows, CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn, CompPoly.CPolynomial.NTTFast.Packed.Native.Line8Fits, CompPoly.CPolynomial.NTTFast.Packed.Native.line8Fits_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.wordOffset_toNat', CompPoly.CPolynomial.NTTFast.Packed.Native.Tile8Fits, CompPoly.CPolynomial.NTTFast.Packed.Native.tile8Fits_iff, CompPoly.CPolynomial.NTTFast.Packed.Native.tile8Fits_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.tile8Fits_usize, CompPoly.CPolynomial.NTTFast.Packed.Native.tile8, CompPoly.CPolynomial.NTTFast.Packed.Native.rowsTiles, CompPoly.CPolynomial.NTTFast.Packed.Native.rowsOfColumns, CompPoly.CPolynomial.NTTFast.Packed.Native.columnCoefficients, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Scaled, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16ScaledLoop, CompPoly.CPolynomial.NTTFast.Packed.Native.pairsScaled, CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversedOdd, CompPoly.CPolynomial.NTTFast.Packed.Native.cosetBlock, CompPoly.CPolynomial.NTTFast.Packed.Native.rangeCount, CompPoly.CPolynomial.NTTFast.Packed.Native.rangesPerChunk, CompPoly.CPolynomial.NTTFast.Packed.Native.chunkCount, CompPoly.CPolynomial.NTTFast.Packed.Native.cosetLde, CompPoly.CPolynomial.NTTFast.Packed.Native.rowChunks, CompPoly.CPolynomial.NTTFast.Packed.Native.joinRows, CompPoly.CPolynomial.NTTFast.Packed.PackedCosetLde, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.cosetLde
statement: formalized
proof: formalized
---

# Batched coset low-degree extension over packed words

`CompPoly.Univariate.NTTFast.Packed.CosetLde`, in [CompPoly/Univariate/NTTFast/Packed/CosetLde.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean), by Gregor Mitscha-Baude.

> The low-degree extension of a row-major `h × w` matrix, `h = 2 ^ logH`, by `2 ^ bits`: each
> column holds the values of a polynomial `p` of degree below `h` on the subgroup of order `h`,
> and output row `r` holds the values of every column's `p` at `shift · ω ^ bitrev r`, where `ω`
> generates the subgroup of order `H = h · 2 ^ bits`. That is Plonky3's `coset_lde_batch`, in the
> bit-reversed row order its two-adic FRI commitment commits.
>
> In that order the output splits into `2 ^ bits` blocks of `h` rows: block `t` holds the coset
> `shift · ω ^ c · ⟨ω ^ (2 ^ bits)⟩`, `c = bitrev t`, in DIF order. So each column is one inverse
> transform followed by `2 ^ bits` forward transforms of size `h`, each of the coefficients
> scaled by the powers of `shift · ω ^ c` (and by `1 / h`), with no padding and no reversal.
>
> The input comes in chunks of consecutive rows of equal heights, so that a caller producing its
> rows in parallel need not join them. Tasks transpose row ranges of the chunks into columns,
> extend each column, and transpose row ranges of the extended columns back into rows. The result
> stays in those row chunks, which a commitment hashes in parallel; `joinRows` copies them into one
> buffer.

`CompPoly.CPolynomial.NTTFast.Packed.cosetTable` (definition, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L44))

> The scaled coset powers `(1 / h) · (shift · ω ^ c) ^ j`, `j < h`, of coset `c` of the
> subgroup of order `h = 2 ^ (D.logN - bits)` in `D`'s.

```lean
def cosetTable (D : NTT.Domain (FastField p)) (bits : Nat) (shift : FastField p) (c : Nat) : Array
    (FastField p)
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan` (structure, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L51))

> A reusable plan for low-degree extensions of `2 ^ (domain.logN - bits)`-row matrices onto
> the coset `shift · ⟨domain.omega⟩`, with certified cached twiddles and coset tables.

```lean
structure LdePlan (p : ℕ) [Mont32Field p] where
  domain : NTT.Domain (FastField p)
  bits : Nat
  bits_le : bits ≤ domain.logN
  shift : FastField p
  log_bound : domain.logN ≤ 32
  byte_bound : 4 * domain.n < USize.size
  forwardTwiddles : Array ByteArray
  inverseTwiddles : Array ByteArray
  cosetTables : Array ByteArray
  forward_eq : forwardTwiddles =
    (NTTFast.Plan.twiddleTable (powDomain domain bits bits_le)).map encode
  inverse_eq : inverseTwiddles =
    (NTTFast.Plan.twiddleTable (powDomain domain bits bits_le).inverse).map encode
  tables_eq : cosetTables =
    (Array.range (2 ^ bits)).map fun c ↦ encode (cosetTable domain bits shift c)
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.ofDomain` (definition, [line 72](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L72))

> Encode the twiddles of the subgroup of order `2 ^ (D.logN - bits)` and the coset tables
> once.

```lean
def ofDomain (D : NTT.Domain (FastField p)) (bits : Nat) (hb : bits ≤ D.logN) (shift : FastField p)
    (h32 : D.logN ≤ 32) (hu : 4 * D.n < USize.size) : LdePlan p
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.logH` (abbreviation, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L99))

> The rows of the input matrix.

```lean
abbrev logH (P : LdePlan p) : Nat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.mul16` (definition, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L107))

> The products of words `i, …, i + 15` of `t` and `a`, stored from word `i` of `out`.

```lean
def mul16 (p : ℕ) [Mont32Field p] (t a : @& ByteArray) (i : USize) (out : ByteArray)
    (h : 4 * (i.toNat + 15) + 3 < t.size ∧ 4 * (i.toNat + 15) + 3 < a.size ∧
      t.size < USize.size ∧ a.size < USize.size) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.mul16Loop` (definition, [line 114](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L114))

> `count` sixteen-word products from word `i`, after one range check.

```lean
def mul16Loop (p : ℕ) [Mont32Field p] (t a : @& ByteArray) :
    (count : Nat) → (i : USize) → (out : ByteArray) →
    4 * (i.toNat + 16 * count) ≤ t.size ∧ 4 * (i.toNat + 16 * count) ≤ a.size ∧
      t.size < USize.size ∧ a.size < USize.size → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.mulWords` (definition, [line 126](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L126))

> The products of words `0, …, n - 1` of `t` and `a`: whole sixteen-word blocks after one
> range check, then word by word.

```lean
def mulWords (p : ℕ) [Mont32Field p] (t a : @& ByteArray) (n : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tileStrided` (definition, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L137))

> The transpose of the `16 × 16` tile whose line `t` is words `q + t * qs, …, q + t * qs + 15`
> of `s`, line `u` stored from word `p + u * ps` of `out`.

```lean
def tileStrided (s : @& ByteArray) (q qs : USize) (out : ByteArray) (p ps : USize) :
    ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeRows` (definition, [line 145](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L145))

> Rows `r0, …, r0 + rows - 1` of columns `c0, …, c0 + n - 1` of a row-major matrix of width
> `w`, transposed: column `c0 + j` at words `j * rows, …`. Whole `16 × 16` tiles move as tiles, a
> block of up to 1024 rows at a time and down the block before across, so that each column receives
> four kilobytes per block and the pages both sides touch stay few; the rest moves word by word.

```lean
def transposeRows (m : @& ByteArray) (w c0 n r0 rows : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn` (definition, [line 159](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L159))

> Column `j` from the transposed row ranges `ps`, each `rows` rows long.

```lean
def gatherColumn (ps : @& Array ByteArray) (rows j : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Line8Fits` (abbreviation, [line 164](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L164))

> Words `q, …, q + 7` fit in `b`, checked on machine words.

```lean
abbrev Line8Fits (b : ByteArray) (q : USize) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.line8Fits_toNat` (theorem, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L166))

```lean
theorem line8Fits_toNat {b : ByteArray} {q : USize} (h : Line8Fits b q) (k : Nat) (hk : k < 8) :
    ((q + OfNat.ofNat k) * 4).toNat = 4 * (q.toNat + k) ∧ 4 * (q.toNat + k) + 4 ≤ b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.wordOffset_toNat'` (theorem, [line 186](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L186))

> A word offset that fits a buffer of `n < USize.size` bytes does not wrap.

```lean
theorem wordOffset_toNat' (i : USize) (h : 4 * i.toNat < USize.size) :
    (i * 4).toNat = 4 * i.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Tile8Fits` (abbreviation, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L193))

> Lines `p + u * ps`, `u < 8`, of eight words fit in `b`, checked on machine words.

```lean
abbrev Tile8Fits (b : ByteArray) (p ps : USize) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tile8Fits_iff` (theorem, [line 197](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L197))

> The check of `Tile8Fits` in natural numbers.

```lean
theorem tile8Fits_iff (b : ByteArray) (p ps : USize) :
    Tile8Fits b p ps ↔ 28 * ps.toNat ≤ b.usize.toNat ∧
      4 * (p.toNat + 7 * ps.toNat + 8) ≤ b.usize.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tile8Fits_toNat` (theorem, [line 229](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L229))

```lean
theorem tile8Fits_toNat {b : ByteArray} {p ps : USize} (h : Tile8Fits b p ps) (u : Nat)
    (hu : u < 8) : ((p + OfNat.ofNat u * ps) * 4).toNat + 4 * 8 ≤ b.size ∧
      ((p + OfNat.ofNat u * ps) * 4).toNat + 4 * 8 < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tile8Fits_usize` (theorem, [line 243](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L243))

> A tile that fits has room for the touched last word.

```lean
theorem tile8Fits_usize {b : ByteArray} {p ps : USize} (h : Tile8Fits b p ps) : 4 ≤ b.usize
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tile8` (definition, [line 251](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L251))

> The transpose of the `8 × 8` tile whose line `t` is words `q, …, q + 7` of `s{t}`, line `u`
> stored from word `p + u * ps` of `out`, if every line fits. Eight lines of eight words fit the
> vector registers.

```lean
def tile8 (s0 s1 s2 s3 s4 s5 s6 s7 : @& ByteArray) (q : USize) (out : ByteArray)
    (p ps : USize) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.rowsTiles` (definition, [line 258](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L258))

> `count` transposed `8 × 8` tiles of the columns `s0, …, s7`: the tile at column word `q + 8 * k`
> goes to the rows of width `w` from word `p + 8 * k * w` of `out`. The columns are bound once, so
> tiles do not touch their reference counts.

```lean
def rowsTiles (s0 s1 s2 s3 s4 s5 s6 s7 : @& ByteArray) (w : USize) :
    Nat → USize → USize → ByteArray → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.rowsOfColumns` (definition, [line 268](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L268))

> Rows `r0, …, r0 + rows - 1` of the row-major matrix with columns `cs`. Whole `8 × 8` tiles
> move as tiles, a block of up to 512 rows at a time so that each block is completed in cache; the
> rest moves word by word.

```lean
def rowsOfColumns (cs : @& Array ByteArray) (r0 rows : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.columnCoefficients` (definition, [line 285](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L285))

> The coefficients of a column, scaled by `h`: its unnormalized inverse transform.

```lean
def columnCoefficients (P : LdePlan p) (col : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Scaled` (definition, [line 291](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L291))

> The first radix-two DIF layer's butterflies `j, …, j + 15` of `c ⊙ T`, `c` and `T` read at
> words `j` and `j + h`, stored at the same words of `out`.

```lean
def pair16Scaled (p : ℕ) [Mont32Field p] (w T c : @& ByteArray) (j i0 i1 : USize)
    (out : ByteArray)
    (h : 4 * (i0.toNat + 15) + 3 < c.size ∧ 4 * (i1.toNat + 15) + 3 < c.size ∧
      4 * (i0.toNat + 15) + 3 < T.size ∧ 4 * (i1.toNat + 15) + 3 < T.size ∧
      4 * (j.toNat + 15) + 3 < w.size ∧ c.size < USize.size ∧ T.size < USize.size ∧
      w.size < USize.size) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16ScaledLoop` (definition, [line 301](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L301))

> `n` batches of `pair16Scaled` from butterfly `j` of half `h`, after one range check.

```lean
def pair16ScaledLoop (p : ℕ) [Mont32Field p] (w T c : @& ByteArray) (h : USize) :
    (n : Nat) → (j : USize) → (out : ByteArray) →
    4 * (h.toNat + j.toNat + 16 * n) ≤ c.size ∧ 4 * (h.toNat + j.toNat + 16 * n) ≤ T.size ∧
      4 * (j.toNat + 16 * n) ≤ w.size ∧ c.size < USize.size ∧ T.size < USize.size ∧
      w.size < USize.size → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pairsScaled` (definition, [line 316](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L316))

> The first radix-two DIF layer of the `2 h`-word `c ⊙ T`, out of place: whole batches of
> sixteen butterflies after one range check, then butterfly by butterfly.

```lean
def pairsScaled (p : ℕ) [Mont32Field p] (w T c : @& ByteArray) (h : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversedOdd` (definition, [line 331](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L331))

> `leafReversed` of an odd leaf after its radix-two layer.

```lean
def leafReversedOdd (p : ℕ) [Mont32Field p] (tw : @& Array ByteArray) (m : Nat)
    (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.cosetBlock` (definition, [line 347](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L347))

> Block `t` of a column's extension: the DIF-order values on coset `bitrev t` of the
> coefficients `c`, scaled by `h`. For an odd leaf the coset table multiplies the coefficients in its
> radix-two layer. For an even leaf the products come first: a first radix-four pass reading both
> the coefficients and the table would stream twelve lines a power of two apart, more than a cache
> set holds.

```lean
def cosetBlock (P : LdePlan p) (c : ByteArray) (t : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.rangeCount` (definition, [line 355](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L355))

> The number of row ranges the input transpose splits into.

```lean
def rangeCount (logRows : Nat) : Nat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.rangesPerChunk` (definition, [line 358](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L358))

> The number of row ranges the input transpose splits each of `chunks` input chunks into.

```lean
def rangesPerChunk (logRows chunks : Nat) : Nat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.chunkCount` (definition, [line 361](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L361))

> The number of output chunks per block of `2 ^ logRows` rows.

```lean
def chunkCount (logRows : Nat) : Nat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.cosetLde` (definition, [line 368](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L368))

> The extension of the `w`-column matrix whose rows are the chunks `ms` of equal heights, in
> order, as row chunks in commitment order. Tasks transpose row ranges of the chunks into columns;
> each column's coefficients are one task, and each of its coset blocks another; each output chunk
> transposes rows of one block as soon as that block's columns are done.

```lean
def cosetLde (P : LdePlan p) (w : Nat) (ms : Array ByteArray) : Array ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.rowChunks` (definition, [line 385](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L385))

> The rows of the row-major matrix `M` of width `w` and `2 ^ logH` rows in `2 ^ k` chunks of
> `2 ^ (logH - k)` consecutive rows, packed: `cosetLde`'s input.

```lean
def rowChunks (M : Array (FastField p)) (w logH k : Nat) : Array ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.joinRows` (definition, [line 390](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L390))

> Row chunks joined into one row-major buffer.

```lean
def joinRows (chunks : Array ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.PackedCosetLde` (class, [line 397](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L397))

> `Native.cosetLde` as compiled for one modulus: an instance sets `run` to it at its concrete
> `p`, where the compiler specializes the kernels.

```lean
class PackedCosetLde (p : ℕ) [Mont32Field p] where
  /-- The compiled extension. -/
  run : LdePlan p → Nat → Array ByteArray → Array ByteArray
  run_eq : run = Native.cosetLde := by rfl
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.cosetLde` (definition, [line 406](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean#L406))

> The extension of the `w`-column packed row-major matrix whose rows are the chunks `ms` of equal
> heights, as row chunks in commitment order, with the field's compiled kernels. The theorems cover
> chunks made by `Native.rowChunks` from a `2 ^ P.logH × w` matrix. Chunks of another size are not
> checked: out-of-range reads give zero words, so the output is not an extension of any matrix.

```lean
def LdePlan.cosetLde [PackedCosetLde p] (P : LdePlan p) (w : Nat)
    (ms : Array ByteArray) : Array ByteArray
```

## Depends on

- [Task graphs](../../../../../data/tasks.md)
- [Planned Coset NTT](../../coset.md)
- [The bit-reversed DFT](difspec.md)
- [Fused final leaf layers and leaf reversal](../part-02/nativelast.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/CosetLde.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLde.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.CosetLde.json)
