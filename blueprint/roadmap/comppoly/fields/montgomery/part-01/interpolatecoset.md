---
catalog: module
lean: Montgomery.Native32.Ext4.powTwo, Montgomery.Native32.Ext4.toSpec_powTwo, Montgomery.Native32.Ext4.toSpec_foldl_add, Montgomery.Native32.cosetNodes, Montgomery.Native32.cosetWeights, Montgomery.Native32.cosetFactor, Montgomery.Native32.interpolateCoset, Montgomery.Native32.getElem_prefixProducts_replicate, Montgomery.Native32.length_cosetNodes, Montgomery.Native32.getElem_cosetNodes, Montgomery.Native32.length_cosetWeights, Montgomery.Native32.toSpec_getElem_cosetWeights, Montgomery.Native32.size_interpolateCoset, Montgomery.Native32.toSpec_getElem_interpolateCoset, Montgomery.Native32.toSpec_ne_cosetNode, Montgomery.Native32.toSpec_interpolateCoset
statement: formalized
proof: formalized
---

# Evaluating polynomials from coset values at an extension point

`CompPoly.Fields.Montgomery.InterpolateCoset`, in [CompPoly/Fields/Montgomery/InterpolateCoset.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean), by Gregor Mitscha-Baude.

> `Montgomery.Native32.interpolateCoset` is Plonky3's `interpolate_coset` for a 32-bit Montgomery
> field `FastField p` and its quartic binomial extension `Ext4 p`. Given a row-major `2^logN × width`
> matrix whose column `j` holds the values of a polynomial `pⱼ` of degree below `2^logN` on the coset
> `s · ⟨ω⟩`, it returns `pⱼ(z)` for every column, for a point `z` of the extension outside the coset:
>
> `pⱼ(z) = (zⁿ - sⁿ) / (n sⁿ) · ∑ᵢ xᵢ / (z - xᵢ) · pⱼ(xᵢ)`, with `xᵢ = s ωⁱ`.
>
> The weights `xᵢ / (z - xᵢ)` are shared by all columns and need one batch inversion.
> `toSpec_interpolateCoset` proves the result equal to `aeval z pⱼ`.

`Montgomery.Native32.Ext4.powTwo` (definition, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L35))

> `z ^ 2 ^ k`, by squaring.

```lean
def powTwo (z : Ext4 p) : ℕ → Ext4 p
```

`Montgomery.Native32.Ext4.toSpec_powTwo` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L39))

```lean
theorem toSpec_powTwo (z : Ext4 p) (k : ℕ) : toSpec (powTwo z k) = toSpec z ^ 2 ^ k
```

`Montgomery.Native32.Ext4.toSpec_foldl_add` (theorem, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L47))

```lean
theorem toSpec_foldl_add (n : ℕ) (g : Fin n → Ext4 p) (a : Ext4 p) :
    toSpec (Fin.foldl n (fun acc i ↦ acc + g i) a) = toSpec a + ∑ i, toSpec (g i)
```

`Montgomery.Native32.cosetNodes` (definition, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L64))

> The nodes `s, s ω, s ω², …` of a coset.

```lean
def cosetNodes (ω s : FastField p) (n : ℕ) : List (FastField p)
```

`Montgomery.Native32.cosetWeights` (definition, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L69))

> The weights `xᵢ / (z - xᵢ)` of the coset nodes, with one batch inversion.

```lean
def cosetWeights (ω s : FastField p) (n : ℕ) (z : Ext4 p) : List (Ext4 p)
```

`Montgomery.Native32.cosetFactor` (definition, [line 75](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L75))

> The scale `(zⁿ - sⁿ) / (n sⁿ)` for `n = 2^logN`.

```lean
def cosetFactor (logN : ℕ) (s : FastField p) (z : Ext4 p) : Ext4 p
```

`Montgomery.Native32.interpolateCoset` (definition, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L83))

> Evaluate each column of a row-major `2^logN × width` matrix of values on the coset `s · ⟨ω⟩`
> at `z`. The barycentric formula requires `z` off the coset, `zⁿ ≠ sⁿ`, as in
> `toSpec_interpolateCoset`. At a coset node every entry is zero, not the column's value there.

```lean
def interpolateCoset (logN : ℕ) (ω s : FastField p) (width : ℕ) (evals : Array (FastField p))
    (z : Ext4 p) :
    Array (Ext4 p)
```

> ### Correctness

`Montgomery.Native32.getElem_prefixProducts_replicate` (theorem, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L99))

```lean
theorem getElem_prefixProducts_replicate (q w : M) (n i : ℕ)
    (hi : i < (List.prefixProducts q (List.replicate n w)).length) :
    (List.prefixProducts q (List.replicate n w))[i] = q * w ^ i
```

`Montgomery.Native32.length_cosetNodes` (theorem, [line 115](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L115))

```lean
theorem length_cosetNodes (ω s : FastField p) (n : ℕ) : (cosetNodes ω s n).length = n
```

`Montgomery.Native32.getElem_cosetNodes` (theorem, [line 119](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L119))

```lean
theorem getElem_cosetNodes (ω s : FastField p) (n i : ℕ) (hi : i < (cosetNodes ω s n).length) :
    (cosetNodes ω s n)[i] = s * ω ^ i
```

`Montgomery.Native32.length_cosetWeights` (theorem, [line 123](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L123))

```lean
theorem length_cosetWeights (ω s : FastField p) (n : ℕ) (z : Ext4 p) :
    (cosetWeights ω s n z).length = n
```

`Montgomery.Native32.toSpec_getElem_cosetWeights` (theorem, [line 128](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L128))

```lean
theorem toSpec_getElem_cosetWeights (ω s : FastField p) (n : ℕ) (z : Ext4 p)
    (hz : ∀ i < n, Ext4.toSpec z ≠ Ext.ofBase (s * ω ^ i)) (i : ℕ)
    (hi : i < (cosetWeights ω s n z).length) :
    Ext4.toSpec (cosetWeights ω s n z)[i] =
      Ext.ofBase (s * ω ^ i) * (Ext4.toSpec z - Ext.ofBase (s * ω ^ i))⁻¹
```

`Montgomery.Native32.size_interpolateCoset` (theorem, [line 158](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L158))

```lean
theorem size_interpolateCoset (logN : ℕ) (ω s : FastField p) (width : ℕ) (evals : Array
    (FastField p))
    (z : Ext4 p) : (interpolateCoset logN ω s width evals z).size = width
```

`Montgomery.Native32.toSpec_getElem_interpolateCoset` (theorem, [line 165](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L165))

> Each output of `interpolateCoset` is the scale times a sum over the rows, for `z` off the
> nodes.

```lean
theorem toSpec_getElem_interpolateCoset (logN : ℕ) (ω s : FastField p) (width : ℕ)
    (evals : Array (FastField p)) (z : Ext4 p)
    (hz : ∀ i < 2 ^ logN, Ext4.toSpec z ≠ Ext.ofBase (s * ω ^ i)) (j : ℕ) (hj : j < width) :
    Ext4.toSpec ((interpolateCoset logN ω s width evals z)[j]'(by
      rw [size_interpolateCoset]; exact hj)) =
      Ext4.toSpec (cosetFactor logN s z) * ∑ i ∈ Finset.range (2 ^ logN),
        evals.getD (i * width + j) 0 •
          (Ext.ofBase (s * ω ^ i) * (Ext4.toSpec z - Ext.ofBase (s * ω ^ i))⁻¹)
```

`Montgomery.Native32.toSpec_ne_cosetNode` (theorem, [line 187](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L187))

> A point whose `n`-th power differs from `sⁿ` is off every node of the coset `s · ⟨ω⟩`.

```lean
theorem toSpec_ne_cosetNode (D : CPolynomial.NTT.Domain (FastField p)) (s : FastField p)
    (z : Ext4 p)
    (hz : Ext4.toSpec z ^ D.n ≠ algebraMap (FastField p) (Ext4.Spec p) s ^ D.n) :
    ∀ i < D.n, Ext4.toSpec z ≠ Ext.ofBase (s * D.omega ^ i)
```

`Montgomery.Native32.toSpec_interpolateCoset` (theorem, [line 199](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean#L199))

> **Correctness of `interpolateCoset`.** If column `j` holds the values of `pⱼ`, of degree below
> `n`, on the coset `s · ⟨ω⟩`, and `z` lies outside the coset, then output `j` is `pⱼ(z)`.

```lean
theorem toSpec_interpolateCoset (D : CPolynomial.NTT.Domain (FastField p)) (s : FastField p)
    (hs : s ≠ 0)
    (width : ℕ) (evals : Array (FastField p)) (z : Ext4 p)
    (hz : Ext4.toSpec z ^ D.n ≠ algebraMap (FastField p) (Ext4.Spec p) s ^ D.n)
    (f : Fin width → (FastField p)[X]) (hf : ∀ j, (f j).degree < D.n)
    (hevals : ∀ (i : D.Idx) (j : Fin width),
      evals.getD (i * width + j) 0 = (f j).eval (s * D.node i))
    (j : Fin width) :
    Ext4.toSpec ((interpolateCoset D.logN D.omega s width evals z)[j.val]'(by
      rw [size_interpolateCoset]; exact j.isLt)) = aeval (Ext4.toSpec z) (f j)
```

## Depends on

- [Batch inversion](../../../data/list/batchinv.md)
- [Fast quartic binomial extensions of 32-bit Montgomery fields](native32ext4.md)
- [NTT Domain](../../../univariate/part-01/ntt/domain.md)

## Proof depends on

- [Barycentric evaluation from a coset into an extension field](../../../univariate/part-01/ntt/cosetbarycentric.md)

## Sources

- [CompPoly/Fields/Montgomery/InterpolateCoset.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCoset.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.InterpolateCoset.json)
