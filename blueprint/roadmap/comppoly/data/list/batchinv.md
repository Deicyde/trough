---
catalog: module
lean: CompPoly.List.prefixProducts, CompPoly.List.productFrom, CompPoly.List.batchInvGo, CompPoly.List.batchInv, CompPoly.List.length_prefixProducts, CompPoly.List.length_batchInvGo, CompPoly.List.length_batchInv, CompPoly.List.prefixProducts_map, CompPoly.List.productFrom_map, CompPoly.List.batchInvGo_map, CompPoly.List.batchInv_map, CompPoly.List.productFrom_eq, CompPoly.List.prefixProducts_append_singleton, CompPoly.List.batchInvGo_spec_reverse, CompPoly.List.batchInv_eq
statement: formalized
proof: formalized
---

# Batch inversion

`CompPoly.Data.List.BatchInv`, in [CompPoly/Data/List/BatchInv.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean), by Gregor Mitscha-Baude.

> Montgomery's trick inverts `n` elements with one inversion and `3 (n - 1)` multiplications: invert
> the product of all elements, then walk back through the prefix products, peeling one factor at a
> time.
>
> The algorithm only needs `*`, `⁻¹` and `1`, so it runs on carriers without a `Field` instance;
> `batchInv_map` transfers it along any map preserving those operations, and `batchInv_eq` proves it
> in a commutative group with zero, for inputs without zeros.

`CompPoly.List.prefixProducts` (definition, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L35))

> The products `q, q x₀, q x₀ x₁, …` of all proper prefixes, each times `q`.

```lean
def prefixProducts (q : K) : List K → List K
```

`CompPoly.List.productFrom` (definition, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L40))

> `q x₀ x₁ ⋯`.

```lean
def productFrom (q : K) : List K → K
```

`CompPoly.List.batchInvGo` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L46))

> Walk the reversed elements and prefix products, peeling one factor off the running inverse at
> each step and prepending that element's inverse to `out`.

```lean
def batchInvGo : List K → List K → K → List K → List K
```

`CompPoly.List.batchInv` (definition, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L51))

> The inverses of all elements, with one inversion.

```lean
def batchInv [Inv K] [One K] (xs : List K) : List K
```

`CompPoly.List.length_prefixProducts` (theorem, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L54))

```lean
theorem length_prefixProducts (q : K) (l : List K) :
    (prefixProducts q l).length = l.length
```

`CompPoly.List.length_batchInvGo` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L60))

```lean
theorem length_batchInvGo (xs ps : List K) (hl : xs.length = ps.length) (acc : K)
    (out : List K) : (batchInvGo xs ps acc out).length = xs.length + out.length
```

`CompPoly.List.length_batchInv` (theorem, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L71))

```lean
theorem length_batchInv [Inv K] [One K] (xs : List K) :
    (batchInv xs).length = xs.length
```

> ### Transfer along structure-preserving maps

`CompPoly.List.prefixProducts_map` (theorem, [line 84](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L84))

```lean
theorem prefixProducts_map (hmul : ∀ a b, f (a * b) = f a * f b) (q : K) (l : List K) :
    prefixProducts (f q) (l.map f) = (prefixProducts q l).map f
```

`CompPoly.List.productFrom_map` (theorem, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L90))

```lean
theorem productFrom_map (hmul : ∀ a b, f (a * b) = f a * f b) (q : K) (l : List K) :
    productFrom (f q) (l.map f) = f (productFrom q l)
```

`CompPoly.List.batchInvGo_map` (theorem, [line 96](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L96))

```lean
theorem batchInvGo_map (hmul : ∀ a b, f (a * b) = f a * f b) (xs ps : List K) (acc : K)
    (out : List K) :
    batchInvGo (xs.map f) (ps.map f) (f acc) (out.map f) = (batchInvGo xs ps acc out).map f
```

`CompPoly.List.batchInv_map` (theorem, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L109))

> Batch inversion commutes with maps preserving `*`, `⁻¹` and `1`.

```lean
theorem batchInv_map [Inv K] [One K] [Inv L] [One L] (hmul : ∀ a b, f (a * b) = f a * f b)
    (hinv : ∀ a, f a⁻¹ = (f a)⁻¹)
    (hone : f 1 = 1) (xs : List K) :
    batchInv (xs.map f) = (batchInv xs).map f
```

> ### Correctness

`CompPoly.List.productFrom_eq` (theorem, [line 125](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L125))

```lean
theorem productFrom_eq (q : K) (l : List K) : productFrom q l = q * l.prod
```

`CompPoly.List.prefixProducts_append_singleton` (theorem, [line 130](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L130))

```lean
theorem prefixProducts_append_singleton (q : K) (l : List K) (x : K) :
    prefixProducts q (l ++ [x]) = prefixProducts q l ++ [q * l.prod]
```

`CompPoly.List.batchInvGo_spec_reverse` (theorem, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L137))

```lean
theorem batchInvGo_spec_reverse (r : List K) (hl : ∀ x ∈ r, x ≠ 0) (q : K) (hq : q ≠ 0)
    (out : List K) :
    batchInvGo r.reverse.reverse (prefixProducts q r.reverse).reverse (q * r.reverse.prod)⁻¹ out =
      r.reverse.map (·⁻¹) ++ out
```

`CompPoly.List.batchInv_eq` (theorem, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean#L160))

> Batch inversion inverts every element of a list without zeros.

```lean
theorem batchInv_eq (xs : List K) (hxs : ∀ x ∈ xs, x ≠ 0) : batchInv xs = xs.map (·⁻¹)
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Data/List/BatchInv.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/List/BatchInv.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Data.List.BatchInv.json)
