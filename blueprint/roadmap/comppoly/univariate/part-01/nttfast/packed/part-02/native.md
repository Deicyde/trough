---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.usize_numeral, CompPoly.CPolynomial.NTTFast.Packed.Native.wordOffset_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.putWord, CompPoly.CPolynomial.NTTFast.Packed.Native.putWords, CompPoly.CPolynomial.NTTFast.Packed.Native.size_putWords, CompPoly.CPolynomial.NTTFast.Packed.Native.toNat_usize_le, CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_toNat_of_le, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.readAt, CompPoly.CPolynomial.NTTFast.Packed.Native.read, CompPoly.CPolynomial.NTTFast.Packed.Native.write, CompPoly.CPolynomial.NTTFast.Packed.Native.write16U, CompPoly.CPolynomial.NTTFast.Packed.Native.Buf, CompPoly.CPolynomial.NTTFast.Packed.Native.store8, CompPoly.CPolynomial.NTTFast.Packed.Native.store8_val, CompPoly.CPolynomial.NTTFast.Packed.Native.zeroWords, CompPoly.CPolynomial.NTTFast.Packed.Native.generateGo, CompPoly.CPolynomial.NTTFast.Packed.Native.generate, CompPoly.CPolynomial.NTTFast.Packed.Native.encodeFields, CompPoly.CPolynomial.NTTFast.Packed.Native.inner, CompPoly.CPolynomial.NTTFast.Packed.Native.readUOffset, CompPoly.CPolynomial.NTTFast.Packed.Native.touch, CompPoly.CPolynomial.NTTFast.Packed.Native.touch_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.lastWord_bound, CompPoly.CPolynomial.NTTFast.Packed.Native.touchLast, CompPoly.CPolynomial.NTTFast.Packed.Native.step16, CompPoly.CPolynomial.NTTFast.Packed.Native.size_storeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.size_step16, CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add16, CompPoly.CPolynomial.NTTFast.Packed.Native.inner16Loop, CompPoly.CPolynomial.NTTFast.Packed.Native.size_inner16Loop, CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.usize_mul_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop, CompPoly.CPolynomial.NTTFast.Packed.Native.inner16, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16, CompPoly.CPolynomial.NTTFast.Packed.Native.size_pair16, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Loop, CompPoly.CPolynomial.NTTFast.Packed.Native.pairInner, CompPoly.CPolynomial.NTTFast.Packed.Native.pairs, CompPoly.CPolynomial.NTTFast.Packed.Native.decode
statement: formalized
proof: formalized
---

# Packed native-storage FFT kernels over 32-bit Montgomery fields

`CompPoly.Univariate.NTTFast.Packed.Native`, in [CompPoly/Univariate/NTTFast/Packed/Native.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean), by Gregor Mitscha-Baude.

> All arithmetic, scheduling and storage are Lean. Packed words are read and written with the
> `ByteArray` little-endian `UInt32` accessors of `CompPoly.Data.ByteArray.Pack`, Lean core's
> proposed `ugetUInt32LE` / `usetUInt32LE`.

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_numeral` (theorem, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L25))

```lean
theorem usize_numeral (n : Nat) (h : n < 4294967296) :
    (OfNat.ofNat n : USize).toNat = n
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.wordOffset_toNat` (theorem, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L30))

> A proved byte range rules out wrapping in the machine-sized byte offset.

```lean
theorem wordOffset_toNat (i o : USize) (h : 4 * (i.toNat + o.toNat) + 3 < USize.size) :
    ((i + o) * 4).toNat = 4 * (i.toNat + o.toNat)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.putWord` (definition, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L39))

> Store word `k` of a batch at byte offset `off + d`, `d = 4 k`, when `k < c`, keeping the
> size.

```lean
def putWord {n : Nat} (s : {x : ByteArray // x.size = n}) (off : USize) (c k : Nat)
    (d : USize) (hd : d.toNat = 4 * k) (v : UInt32)
    (h : off.toNat + 4 * c ≤ n ∧ off.toNat + 4 * c < USize.size) :
    {x : ByteArray // x.size = n}
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.putWords` (definition, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L51))

> Store the first `c` of sixteen words from byte offset `off`.

```lean
def putWords {n : Nat} (s : {x : ByteArray // x.size = n}) (off : USize) (c : Nat)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32)
    (h : off.toNat + 4 * c ≤ n ∧ off.toNat + 4 * c < USize.size) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.size_putWords` (theorem, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L70))

```lean
theorem size_putWords {n : Nat} (s : {x : ByteArray // x.size = n}) (off : USize) (c : Nat)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) (h) :
    (putWords s off c v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 h).size = n
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.toNat_usize_le` (theorem, [line 76](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L76))

```lean
theorem toNat_usize_le (b : ByteArray) : b.usize.toNat ≤ b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_toNat_of_le` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L80))

> `x + y` does not wrap.

```lean
theorem usize_add_toNat_of_le (x y : USize) (h : x ≤ x + y) :
    (x + y).toNat = x.toNat + y.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords` (definition, [line 93](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L93))

> Overwrite at most sixteen little-endian words, preserving shared inputs. The range checks run
> on machine words.

```lean
def storeWords (b : ByteArray) (offset : USize) (count : UInt8)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.readAt` (definition, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L107))

> Word `i + o`, or zero unless its four bytes are in range.

```lean
def readAt (b : @& ByteArray) (i o : USize) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.read` (definition, [line 110](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L110))

> Read word `i`, returning zero when it is out of range.

```lean
def read (b : @& ByteArray) (i : @& Nat) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write` (definition, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L113))

> Write word `i` when it is in range. Check the index before converting it.

```lean
def write (b : ByteArray) (i : @& Nat) (v : UInt32) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write16U` (definition, [line 118](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L118))

> Overwrite sixteen words from word index `i`.

```lean
def write16U (b : ByteArray) (i : USize) (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13
  v14 v15 : UInt32) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Buf` (abbreviation, [line 122](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L122))

> A buffer of `n` bytes.

```lean
abbrev Buf (n : Nat) : Type
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.store8` (definition, [line 126](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L126))

> Overwrite eight words of a buffer from byte offset `o`, with the range proved instead of
> checked.

```lean
def store8 {n : Nat} (b : Buf n) (o : USize) (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32)
    (h : o.toNat + 4 * 8 ≤ n ∧ o.toNat + 4 * 8 < USize.size) : Buf n
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.store8_val` (theorem, [line 131](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L131))

> The proved store is the checked one.

```lean
theorem store8_val {n : Nat} (b : Buf n) (o : USize) (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32) (h)
    (hs : n < USize.size) :
    (store8 b o v0 v1 v2 v3 v4 v5 v6 v7 h).1 =
      storeWords b.1 o 8 v0 v1 v2 v3 v4 v5 v6 v7 0 0 0 0 0 0 0 0
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.zeroWords` (definition, [line 158](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L158))

> A buffer of `n` zero words, for kernels that store their output words in place.

```lean
def zeroWords (n : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.generateGo` (definition, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L160))

> Store `f i` up to `f (i + n - 1)` at words `i` up to `i + n - 1`.

```lean
def generateGo (f : Nat → UInt32) : Nat → Nat → ByteArray → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.generate` (definition, [line 164](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L164))

> The words `f 0, …, f (n - 1)`, overwriting a zero buffer word by word.

```lean
def generate (n : Nat) (f : Nat → UInt32) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.encodeFields` (definition, [line 168](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L168))

> Pack a field array.

```lean
def encodeFields (a : Array (FastField p)) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner` (definition, [line 171](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L171))

```lean
def inner (p : ℕ) [Mont32Field p] (th tl : ByteArray) (q j i0 i1 i2 i3 : Nat)
    (b : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.readUOffset` (definition, [line 190](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L190))

```lean
def readUOffset (b : @& ByteArray) (i : USize) (o : USize)
    (h : 4 * (i.toNat + o.toNat) + 3 < b.size ∧ b.size < USize.size) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.touch` (definition, [line 196](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L196))

> The word at byte offset `o` of `b` written back unchanged. The result is exclusive, so a
> kernel that starts from it lets the compiler drop the exclusivity checks of its later stores: its
> loads then interleave with them instead of being held, spilled, until the first one.

```lean
def touch (b : ByteArray) (o : USize) (h : o.toNat + 4 ≤ b.size) : Buf b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.touch_eq` (theorem, [line 199](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L199))

```lean
theorem touch_eq (b : ByteArray) (o : USize) (h) : (touch b o h).1 = b
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastWord_bound` (theorem, [line 203](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L203))

> The last word of a buffer of at least four bytes fits it.

```lean
theorem lastWord_bound (b : ByteArray) (h : 4 ≤ b.usize) : (b.usize - 4).toNat + 4 ≤ b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.touchLast` (definition, [line 212](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L212))

> The buffer with its last word written back unchanged: exclusive, like `touch`, and away from
> the words a kernel reads, so that its loads do not wait for the store.

```lean
def touchLast (b : ByteArray) (h : 4 ≤ b.usize) : Buf b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.step16` (definition, [line 216](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L216))

```lean
def step16 (p : ℕ) [Mont32Field p] (th tl : @& ByteArray) (j j1 i0 i1 i2 i3 : USize) (b : ByteArray)
    (h : 4 * (i0.toNat + 15) + 3 < b.size ∧
      4 * (i1.toNat + 15) + 3 < b.size ∧
      4 * (i2.toNat + 15) + 3 < b.size ∧
      4 * (i3.toNat + 15) + 3 < b.size ∧
      4 * (j1.toNat + 15) + 3 < th.size ∧
      4 * (j.toNat + 15) + 3 < th.size ∧
      4 * (j.toNat + 15) + 3 < tl.size ∧
      b.size < USize.size ∧
      th.size < USize.size ∧
      tl.size < USize.size) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.size_storeWords` (theorem, [line 229](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L229))

> Batch stores keep the buffer size.

```lean
theorem size_storeWords (b : ByteArray) (offset : USize) (count : UInt8)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) :
    (storeWords b offset count v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14
      v15).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.size_step16` (theorem, [line 241](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L241))

> The sixteen-cell kernel keeps the buffer size.

```lean
theorem size_step16 (th tl : ByteArray) (j j1 i0 i1 i2 i3 : USize) (b : ByteArray) (h) :
    (step16 p th tl j j1 i0 i1 i2 i3 b h).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add16` (theorem, [line 247](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L247))

> Advancing a machine index by one batch inside a buffer cannot wrap.

```lean
theorem usize_add16 (i : USize) (n : Nat) (h : i.toNat + 16 ≤ n) (hn : n < USize.size) :
    (i + 16).toNat = i.toNat + 16
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner16Loop` (definition, [line 255](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L255))

> `n` sixteen-cell batches at machine indices whose ranges were checked once.

```lean
def inner16Loop (p : ℕ) [Mont32Field p] (th tl : @& ByteArray) : (n : Nat) →
    (j j1 i0 i1 i2 i3 : USize) →
    (b : ByteArray) → 4 * (i0.toNat + 16 * n) ≤ b.size ∧ 4 * (i1.toNat + 16 * n) ≤ b.size ∧
      4 * (i2.toNat + 16 * n) ≤ b.size ∧ 4 * (i3.toNat + 16 * n) ≤ b.size ∧
      4 * (j1.toNat + 16 * n) ≤ th.size ∧ 4 * (j.toNat + 16 * n) ≤ th.size ∧
      4 * (j.toNat + 16 * n) ≤ tl.size ∧ b.size < USize.size ∧ th.size < USize.size ∧
      tl.size < USize.size → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.size_inner16Loop` (theorem, [line 275](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L275))

> The batch loop keeps the buffer size.

```lean
theorem size_inner16Loop (th tl : ByteArray) : ∀ (n : Nat) (j j1 i0 i1 i2 i3 : USize)
    (b : ByteArray) (h), (inner16Loop p th tl n j j1 i0 i1 i2 i3 b h).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_toNat` (theorem, [line 282](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L282))

> `x + y` does not wrap below the machine word size.

```lean
theorem usize_add_toNat (x y : USize) (h : x.toNat + y.toNat < USize.size) :
    (x + y).toNat = x.toNat + y.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_mul_toNat` (theorem, [line 288](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L288))

> `k * y` does not wrap below the machine word size.

```lean
theorem usize_mul_toNat (k : Nat) (y : USize) (hk : k < 4294967296)
    (h : k * y.toNat < USize.size) : (OfNat.ofNat k * y : USize).toNat = k * y.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop` (definition, [line 296](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L296))

> `count` radix-four blocks of quarter `q = 16 n` from word `base`, each in `n` batches of
> sixteen cells, after one range check for all of them.

```lean
def blocks16Loop (p : ℕ) [Mont32Field p] (th tl : @& ByteArray) (n : Nat) (q : USize) :
    (count : Nat) → (base : USize) → (b : ByteArray) →
    4 * (base.toNat + 4 * q.toNat * count) ≤ b.size ∧ 16 * n = q.toNat ∧
      4 * (2 * q.toNat) ≤ th.size ∧ 4 * q.toNat ≤ tl.size ∧ b.size < USize.size ∧
      th.size < USize.size ∧ tl.size < USize.size → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner16` (definition, [line 324](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L324))

> The radix-four inner loop: whole sixteen-cell batches after one range check, then the
> scalar tail.

```lean
def inner16 (p : ℕ) [Mont32Field p] (th tl : ByteArray) (q j i0 i1 i2 i3 : Nat)
    (b : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16` (definition, [line 341](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L341))

> Sixteen radix-two DIF butterflies between the words from `i0` and from `i1`, with twiddles
> from word `j` of `w`.

```lean
def pair16 (p : ℕ) [Mont32Field p] (w : @& ByteArray) (j i0 i1 : USize) (b : ByteArray)
    (h : 4 * (i0.toNat + 15) + 3 < b.size ∧ 4 * (i1.toNat + 15) + 3 < b.size ∧
      4 * (j.toNat + 15) + 3 < w.size ∧ b.size < USize.size ∧ w.size < USize.size) :
    ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.size_pair16` (theorem, [line 347](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L347))

```lean
theorem size_pair16 (w : ByteArray) (j i0 i1 : USize) (b : ByteArray) (h) :
    (pair16 p w j i0 i1 b h).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Loop` (definition, [line 354](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L354))

> `n` batches of sixteen radix-two butterflies after one range check.

```lean
def pair16Loop (p : ℕ) [Mont32Field p] (w : @& ByteArray) : (n : Nat) → (j i0 i1 : USize) →
    (b : ByteArray) →
    4 * (i0.toNat + 16 * n) ≤ b.size ∧ 4 * (i1.toNat + 16 * n) ≤ b.size ∧
      4 * (j.toNat + 16 * n) ≤ w.size ∧ b.size < USize.size ∧ w.size < USize.size → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pairInner` (definition, [line 370](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L370))

> Radix-two DIF butterflies `j, …, q - 1` between the words from `i0` and from `i1`, with
> twiddles from word `j` of `w`: the scalar loop.

```lean
def pairInner (p : ℕ) [Mont32Field p] (w : @& ByteArray) (q j i0 i1 : Nat)
    (b : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pairs` (definition, [line 383](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L383))

> The radix-two inner loop: whole sixteen-butterfly batches after one range check, then the
> scalar tail.

```lean
def pairs (p : ℕ) [Mont32Field p] (w : @& ByteArray) (q j i0 i1 : Nat)
    (b : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.decode` (definition, [line 393](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean#L393))

```lean
def decode (p : ℕ) [Mont32Field p] (logN : Nat) (b : ByteArray) (nInv : UInt32)
    (inverse : Bool) : Array (FastField p)
```

## Depends on

- [Packed arrays of fixed-width elements](../../../../../data/bytearray/packed.md)
- [Raw Montgomery words for the packed FFT](../part-01/arithmetic.md)
- [Array builders and slices used by the packed kernels and their refinements](../part-01/arrays.md)
- [Thirty-two-bit word reversal for bit-reversed indexing](../../reverse32.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Native.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Native.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Native.json)
