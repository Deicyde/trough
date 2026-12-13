---
catalog: module
lean: Montgomery.Native32.Ext4.normK0, Montgomery.Native32.Ext4.normK1, Montgomery.Native32.Ext4.normAt, Montgomery.Native32.Ext4.twoW, Montgomery.Native32.Ext4.adj0, Montgomery.Native32.Ext4.adj1, Montgomery.Native32.Ext4.adj2, Montgomery.Native32.Quad, Montgomery.Native32.Quad.combine, Montgomery.Native32.decodeWords, Montgomery.Native32.InterpolatePacked.Acc, Montgomery.Native32.InterpolatePacked.blockRows, Montgomery.Native32.InterpolatePacked.wordField, Montgomery.Native32.InterpolatePacked.wordField_val, Montgomery.Native32.InterpolatePacked.readField, Montgomery.Native32.InterpolatePacked.forward, Montgomery.Native32.InterpolatePacked.size_forward, Montgomery.Native32.InterpolatePacked.usize_four_mul, Montgomery.Native32.InterpolatePacked.usize_add_lt, Montgomery.Native32.InterpolatePacked.backward, Montgomery.Native32.InterpolatePacked.size_backward, Montgomery.Native32.InterpolatePacked.dot1, Montgomery.Native32.InterpolatePacked.dot4, Montgomery.Native32.InterpolatePacked.dot_bound, Montgomery.Native32.InterpolatePacked.toUSize_toNat_of_lt, Montgomery.Native32.InterpolatePacked.BlockFits, Montgomery.Native32.InterpolatePacked.blockFits_dot, Montgomery.Native32.InterpolatePacked.addColumns4, Montgomery.Native32.InterpolatePacked.columns4, Montgomery.Native32.InterpolatePacked.addColumn, Montgomery.Native32.InterpolatePacked.columns1, Montgomery.Native32.InterpolatePacked.blocks, Montgomery.Native32.InterpolatePacked.leaf, Montgomery.Native32.InterpolatePacked.join, Montgomery.Native32.InterpolatePacked.tree, Montgomery.Native32.InterpolatePacked.run, Montgomery.Native32.PackedInterpolation, Montgomery.Native32.interpolateCosetPacked
statement: formalized
proof: formalized
---

# Coset interpolation over packed words

`CompPoly.Fields.Montgomery.InterpolateCosetPacked`, in [CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean), by Gregor Mitscha-Baude.

> `Montgomery.Native32.interpolateCosetPacked` is `interpolateCoset` on a row-major matrix of
> Montgomery words in a `ByteArray`, Plonky3's layout, for any `Mont32Field p` with a quartic
> binomial extension. The implementation `InterpolatePacked.run` is generic and `@[specialize]`d;
> `interpolateCosetPacked` calls it through the class `PackedInterpolation p`, whose instances
> compile it once for a concrete field (`KoalaBear/InterpolateCoset.lean`,
> `BabyBear/InterpolateCoset.lean`).
>
> * **Base-field weights.** For `t = z₀ - x`, the inverse of `z - x` is `(b₀ + t b₁ + t² b₂ + t³) / N`
>   with extension constants `bₖ` that depend on `z` only and the norm `N = N(t)` of `z - x`. So the
>   weight `x / (z - x)` is `∑ₖ vₖ bₖ` for the base-field values `vₖ = x tᵏ / N`, and every column
>   sum is `∑ₖ Sₖ bₖ` for the base-field sums `Sₖ = ∑ᵢ eᵢ vᵢₖ`.
> * **Blocks.** Rows are processed in blocks: one pass stores each row's node, `t²`, norm and
>   prefix product of norms, one base-field inversion inverts the block's product, and a backward
>   pass overwrites each row with its four weights. The column sums then read the block back.
> * **Lazy sums.** A column sum accumulates unreduced 64-bit products, with one conditional
>   subtraction per product and one Montgomery reduction per block; four columns share each row's
>   weights.
> * **Tasks.** Row ranges run on parallel tasks, the caller taking the lowest.
>
> `interpolateCosetPacked_eq` proves the result equal to `interpolateCoset` on the decoded words for
> every point off the coset.

`Montgomery.Native32.Ext4.normK0` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L46))

> `W z₂² - 2 W z₁ z₃`: `g₀(z - x) = t² + k₀` for `t = z₀ - x`.

```lean
def normK0 (z : Ext4 p) : FastField p
```

`Montgomery.Native32.Ext4.normK1` (definition, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L50))

> `-z₁² - W z₃²`: `g₁(z - x) = 2 z₂ t + k₁` for `t = z₀ - x`.

```lean
def normK1 (z : Ext4 p) : FastField p
```

`Montgomery.Native32.Ext4.normAt` (definition, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L54))

> The norm `g₀² - W g₁²` of `z - x` from `t = z₀ - x`, `t2 = t²` and the constants `k₀`, `k₁`
> and `2 z₂`.

```lean
def normAt (k0 k1 z2x2 t t2 : FastField p) : FastField p
```

`Montgomery.Native32.Ext4.twoW` (definition, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L60))

> `2 W a`.

```lean
def twoW (a : FastField p) : FastField p
```

`Montgomery.Native32.Ext4.adj0` (definition, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L63))

> `b₀` in `σ(z - x) (g₀ - g₁ X²) = b₀ + t b₁ + t² b₂ + t³`.

```lean
def adj0 (z : Ext4 p) : Ext4 p
```

`Montgomery.Native32.Ext4.adj1` (definition, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L68))

> `b₁` in `σ(z - x) (g₀ - g₁ X²) = b₀ + t b₁ + t² b₂ + t³`.

```lean
def adj1 (z : Ext4 p) : Ext4 p
```

`Montgomery.Native32.Ext4.adj2` (definition, [line 72](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L72))

> `b₂` in `σ(z - x) (g₀ - g₁ X²) = b₀ + t b₁ + t² b₂ + t³`.

```lean
def adj2 (z : Ext4 p) : Ext4 p
```

`Montgomery.Native32.Quad` (structure, [line 84](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L84))

> Four base-field sums: a column sum's coordinates over `b₀, b₁, b₂, 1`.

```lean
structure Quad (p : ℕ) [Mont32Field p] where
  s0 : FastField p
  s1 : FastField p
  s2 : FastField p
  s3 : FastField p
```

`Montgomery.Native32.Quad.combine` (definition, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L97))

> `s₀ b₀ + s₁ b₁ + s₂ b₂ + s₃` for the point `z`.

```lean
def combine [Binomial4 p] (z : Ext4 p) (q : Quad p) : Ext4 p
```

`Montgomery.Native32.decodeWords` (definition, [line 104](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L104))

> The words of a byte array, as residues.

```lean
def decodeWords (p : ℕ) [Mont32Field p] (b : ByteArray) : Array (FastField p)
```

`Montgomery.Native32.InterpolatePacked.Acc` (abbreviation, [line 110](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L110))

> A lazy column-sum accumulator.

```lean
abbrev Acc (p : ℕ) [Mont32Field p] : Type
```

`Montgomery.Native32.InterpolatePacked.blockRows` (definition, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L113))

> Rows per block.

```lean
def blockRows : ℕ
```

`Montgomery.Native32.InterpolatePacked.wordField` (definition, [line 116](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L116))

> A stored residue; a word from the modulus up reads as zero.

```lean
def wordField (p : ℕ) [P : Mont32Field p] (x : UInt32) : FastField p
```

`Montgomery.Native32.InterpolatePacked.wordField_val` (theorem, [line 121](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L121))

```lean
theorem wordField_val (x : FastField p) : wordField p x.val = x
```

`Montgomery.Native32.InterpolatePacked.readField` (definition, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L127))

> Word `i + o` of a buffer of residues.

```lean
def readField (p : ℕ) [Mont32Field p] (b : @& ByteArray) (i o : USize)
    (h : 4 * (i.toNat + o.toNat) + 3 < b.size ∧ b.size < USize.size) : FastField p
```

`Montgomery.Native32.InterpolatePacked.forward` (definition, [line 135](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L135))

> `n` rows from row `i` of a block, from node `x`: store `x`, `t²`, the norm `N` of `z - x` and
> the product `acc` of the norms before it at words `4 i, …, 4 i + 3`. Returns the buffer, the
> product of all norms and the next node.

```lean
def forward [Binomial4 p]
    (ω z0 k0 k1 z2x2 : FastField p) : ℕ → USize → FastField p → FastField p → ByteArray →
    ByteArray × FastField p × FastField p
```

`Montgomery.Native32.InterpolatePacked.size_forward` (theorem, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L146))

```lean
theorem size_forward [Binomial4 p] (ω z0 k0 k1 z2x2 : FastField p) (n : ℕ) (i : USize)
    (x acc : FastField p)
    (buf : ByteArray) : (forward ω z0 k0 k1 z2x2 n i x acc buf).1.size = buf.size
```

`Montgomery.Native32.InterpolatePacked.usize_four_mul` (theorem, [line 153](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L153))

```lean
theorem usize_four_mul (j : USize) (n : ℕ) (h : 16 * j.toNat ≤ n) (hn : n < USize.size) :
    (4 * j).toNat = 4 * j.toNat
```

`Montgomery.Native32.InterpolatePacked.usize_add_lt` (theorem, [line 159](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L159))

```lean
theorem usize_add_lt (a b : USize) (h : a.toNat + b.toNat < USize.size) :
    (a + b).toNat = a.toNat + b.toNat
```

`Montgomery.Native32.InterpolatePacked.backward` (definition, [line 168](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L168))

> `n` rows back from row `i` of a block: `inv` inverts the product of the norms before row `i`.
> Row `i - 1`'s norm inverse is `inv` times its prefix product; its words become its weights
> `u, u t, u t², u t³` for `u = x / N`, and `inv` times its norm inverts the earlier prefix.

```lean
def backward (z0 : FastField p) : (n : ℕ) → (i : USize) → FastField p → (buf : ByteArray) →
    16 * i.toNat ≤ buf.size ∧ buf.size < USize.size ∧ n ≤ i.toNat → ByteArray
```

`Montgomery.Native32.InterpolatePacked.size_backward` (theorem, [line 190](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L190))

```lean
theorem size_backward (z0 : FastField p) (n : ℕ) (i : USize) (inv : FastField p) (buf : ByteArray)
    (h) :
    (backward z0 n i inv buf h).size = buf.size
```

`Montgomery.Native32.InterpolatePacked.dot1` (definition, [line 200](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L200))

> One column of `n` block rows: `e` steps through the column's words by `width`, `w` through
> the rows' weights.

```lean
def dot1 (p : ℕ) [Mont32Field p] (evals buf : @& ByteArray) (width : USize) : (n : ℕ) →
    (e w : USize) →
    (a0 a1 a2 a3 : Acc p) →
    (∀ r < n, 4 * (e.toNat + r * width.toNat) + 3 < evals.size) ∧ evals.size < USize.size ∧
      4 * (w.toNat + 4 * n) ≤ buf.size ∧ buf.size < USize.size → Quad p
```

`Montgomery.Native32.InterpolatePacked.dot4` (definition, [line 233](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L233))

> Four adjacent columns of `n` block rows, sharing each row's weights.

```lean
def dot4 (p : ℕ) [Mont32Field p] (evals buf : @& ByteArray) (width : USize) : (n : ℕ) →
    (e w : USize) →
    (a0 a1 a2 a3 b0 b1 b2 b3 c0 c1 c2 c3 d0 d1 d2 d3 : Acc p) →
    (∀ r < n, 4 * (e.toNat + r * width.toNat + 3) + 3 < evals.size) ∧
      evals.size < USize.size ∧ 4 * (w.toNat + 4 * n) ≤ buf.size ∧ buf.size < USize.size →
    Quad p × Quad p × Quad p × Quad p
```

`Montgomery.Native32.InterpolatePacked.dot_bound` (theorem, [line 273](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L273))

```lean
theorem dot_bound (row b width c r k : ℕ) (hr : r < b) (hc : c + k + 1 ≤ width) :
    row * width + c + r * width + k < (row + b) * width
```

`Montgomery.Native32.InterpolatePacked.toUSize_toNat_of_lt` (theorem, [line 280](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L280))

```lean
theorem toUSize_toNat_of_lt (a n : ℕ) (h : a < n) (hn : n < USize.size) : a.toUSize.toNat = a
```

`Montgomery.Native32.InterpolatePacked.BlockFits` (definition, [line 285](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L285))

> The block's evaluation words and weights fit: rows `row, …, row + b - 1` of a
> `width`-column matrix in `evals`, and `b` rows of weights in `buf`.

```lean
def BlockFits (evals buf : ByteArray) (width row b : ℕ) : Prop
```

`Montgomery.Native32.InterpolatePacked.blockFits_dot` (theorem, [line 289](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L289))

```lean
theorem blockFits_dot {evals buf : ByteArray} {width row b : ℕ}
    (h : BlockFits evals buf width row b) (c k : ℕ) (hc : c + k + 1 ≤ width) :
    (∀ r < b, 4 * ((row * width + c).toUSize.toNat + r * width.toUSize.toNat + k) + 3 <
      evals.size) ∧ evals.size < USize.size ∧ 4 * ((0 : USize).toNat + 4 * b) ≤ buf.size ∧
      buf.size < USize.size
```

`Montgomery.Native32.InterpolatePacked.addColumns4` (definition, [line 306](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L306))

> Add the block's sums of the four columns from `c` into `sums`.

```lean
def addColumns4 (p : ℕ) [Mont32Field p] (evals buf : @& ByteArray) (width row b : ℕ)
    (hfit : BlockFits evals buf width row b) (c : ℕ) (hc : c + 4 ≤ width) (sums : Array (Quad p)) :
    Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.columns4` (definition, [line 317](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L317))

> Add the block's sums of `g` groups of four columns from column `c` into `sums`.

```lean
def columns4 (p : ℕ) [Mont32Field p] (evals buf : @& ByteArray) (width row b : ℕ)
    (hfit : BlockFits evals buf width row b) :
    (g c : ℕ) → c + 4 * g ≤ width → Array (Quad p) → Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.addColumn` (definition, [line 327](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L327))

> Add the block's sum of column `c` into `sums`.

```lean
def addColumn (p : ℕ) [Mont32Field p] (evals buf : @& ByteArray) (width row b : ℕ)
    (hfit : BlockFits evals buf width row b) (c : ℕ) (hc : c + 1 ≤ width) (sums : Array (Quad p)) :
    Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.columns1` (definition, [line 338](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L338))

> Add the block's sums of `k` single columns from column `c` into `sums`.

```lean
def columns1 (p : ℕ) [Mont32Field p] (evals buf : @& ByteArray) (width row b : ℕ)
    (hfit : BlockFits evals buf width row b) :
    (k c : ℕ) → c + k ≤ width → Array (Quad p) → Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.blocks` (definition, [line 348](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L348))

> Blocks of rows from `row` up to `hi`, `k` of them, from node `x`.

```lean
def blocks [Binomial4 p] (evals : @& ByteArray) (ω z0 k0 k1 z2x2 : FastField p) (width hi : ℕ) :
    (k row : ℕ) → FastField p → (buf : ByteArray) → Array (Quad p) →
    row ≤ hi ∧ 4 * (hi * width) ≤ evals.size ∧ evals.size < USize.size ∧
      buf.size = 16 * blockRows → Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.leaf` (definition, [line 378](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L378))

> The column sums of rows `lo, …, hi - 1`.

```lean
def leaf [Binomial4 p] (evals : @& ByteArray) (ω s : FastField p) (z : Ext4 p) (width lo hi : ℕ)
    (h : lo ≤ hi ∧ 4 * (hi * width) ≤ evals.size ∧ evals.size < USize.size) : Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.join` (definition, [line 386](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L386))

> Add the lower half's sums, computed by the caller, to the upper half's task.

```lean
def join (upper : Task (Array (Quad p))) (low : Unit → Array
    (Quad p)) : Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.tree` (definition, [line 394](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L394))

> The column sums of rows `lo, …, hi - 1` over `2 ^ depth` tasks; the caller takes the lowest
> range.

```lean
def tree [Binomial4 p] (evals : ByteArray) (ω s : FastField p) (z : Ext4 p) (width : ℕ) (lo hi : ℕ)
    (h : lo ≤ hi ∧ 4 * (hi * width) ≤ evals.size ∧ evals.size < USize.size) : ℕ → Array (Quad p)
```

`Montgomery.Native32.InterpolatePacked.run` (definition, [line 407](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L407))

> `interpolateCoset` on a row-major `2^logN × width` matrix of Montgomery words, over up to
> `2 ^ logTasks` tasks.

```lean
def run [Binomial4 p] (logN : ℕ) (ω s : FastField p) (width : ℕ) (evals : ByteArray)
    (z : Ext4 p) (logTasks : ℕ) : Array (Ext4 p)
```

`Montgomery.Native32.PackedInterpolation` (class, [line 420](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L420))

> `InterpolatePacked.run` as compiled for one field: an instance sets `run` to it at the
> field's concrete modulus, where the compiler specializes the loops.

```lean
class PackedInterpolation (p : ℕ) [Mont32Field p] [Binomial4 p] where
  /-- The compiled interpolation. -/
  run : ℕ → FastField p → FastField p → ℕ → ByteArray → Ext4 p → ℕ → Array (Ext4 p)
  run_eq : run = InterpolatePacked.run := by rfl
```

`Montgomery.Native32.interpolateCosetPacked` (definition, [line 429](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean#L429))

> `interpolateCoset` on a row-major `2^logN × width` matrix of Montgomery words, over up to
> `2 ^ logTasks` tasks, with the field's compiled loops. Like `interpolateCoset`, it requires `z` off
> the coset (`interpolateCosetPacked_eq`); at a coset node the result is not the column's value.

```lean
def interpolateCosetPacked [Binomial4 p] [PackedInterpolation p] (logN : ℕ) (ω s : FastField p)
    (width : ℕ) (evals : ByteArray) (z : Ext4 p) (logTasks : ℕ := 3) : Array (Ext4 p)
```

## Depends on

- [Evaluating polynomials from coset values at an extension point](interpolatecoset.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](../../../univariate/part-01/nttfast/packed/part-02/native.md)

## Sources

- [CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/InterpolateCosetPacked.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.InterpolateCosetPacked.json)
