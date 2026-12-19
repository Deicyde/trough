---
catalog: module
lean: AdditiveNTT.Coset.novelBasisRatio, AdditiveNTT.Coset.normalized_sq_eq, AdditiveNTT.Coset.novelBasisRatio_cantor, AdditiveNTT.Coset.novelBasisMulWTerms, AdditiveNTT.Coset.novelBasisMulXColumn, AdditiveNTT.Coset.novelBasisMulXMatrix, AdditiveNTT.Coset.novelBasisMulXLin, AdditiveNTT.Coset.novelBasisMulX_eval
statement: formalized
proof: formalized
---

# Multiplication by `X` in the novel polynomial basis

`CompPoly.Fields.Binary.AdditiveNTT.MulX`, in [CompPoly/Fields/Binary/AdditiveNTT/MulX.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean), by Quang Dao.

> In the novel polynomial basis of [LCH14], each set bit `l` of `w` contributes a factor
> `Ŵ_l` to `X_w`. Since `X = β 0 · Ŵ_0`, multiplying by `X` starts at the lowest bit.
> At each set bit, `normalized_sq_eq` replaces `Ŵ_l²` by `Ŵ_l + a_l Ŵ_{l+1}`. The first
> term keeps the current index. The second clears bit `l` and carries to the next bit.
>
> `novelBasisMulXMatrix` drops the term of index `2 ^ c` in the last column.
> `novelBasisMulX_eval` proves that in characteristic 2, under `Independent β c`, the
> matrix multiplies the value at `x` by `x` when the last input coefficient is zero.
>
> ## References
>
> * [Lin, S.-J., Chung, W.-H., and Han, Y. S., *Novel polynomial basis and its application
>     to Reed-Solomon erasure codes*][LCH14]

`AdditiveNTT.Coset.novelBasisRatio` (definition, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L39))

> The coefficient of `Ŵ_{l+1}` in the expansion of `Ŵ_l²`.

```lean
def novelBasisRatio (β : ℕ → F) (l : ℕ) : F
```

`AdditiveNTT.Coset.normalized_sq_eq` (theorem, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L43))

> Squaring a normalized subspace polynomial gives a linear combination of it and the next.

```lean
theorem normalized_sq_eq [CharP F 2] {β : ℕ → F} {c l : ℕ} (hβ : Independent β c)
    (hl : l + 1 < c) (x : F) :
    normalized β l x ^ 2 =
      normalized β l x + novelBasisRatio β l * normalized β (l + 1) x
```

`AdditiveNTT.Coset.novelBasisRatio_cantor` (theorem, [line 55](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L55))

> On a Cantor basis, both normalization factors equal one.

```lean
theorem novelBasisRatio_cantor [CharP F 2] {β : ℕ → F} {l : ℕ} (hβ : IsCantor β (l + 2)) :
    novelBasisRatio β l = 1
```

`AdditiveNTT.Coset.novelBasisMulWTerms` (definition, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L64))

> Carry expansion of `Ŵ_l · X_w` as pairs of indices and coefficients.
> In characteristic 2, when `Independent β c`, `fuel + l = c`, and `w + 2 ^ l < 2 ^ c`, the
> sum of `p.2 * novel β c p.1 x` over the returned list equals `normalized β l x * novel β c w x`.
> Each carry consumes one unit of fuel, so `fuel` covers all carries up to bit `l + fuel - 1`.

```lean
def novelBasisMulWTerms (β : ℕ → F) : (fuel l w : ℕ) → List (ℕ × F)
```

`AdditiveNTT.Coset.novelBasisMulXColumn` (definition, [line 78](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L78))

> Carry expansion of `X · X_w` scaled by `X = β 0 · Ŵ_0`, with fuel `c`.
> In characteristic 2, when `Independent β c` and `w + 1 < 2 ^ c`, every term has index
> below `2 ^ c` and the list evaluates to `x * novel β c w x`. For the boundary index
> `w = 2 ^ c - 1`, the overflow term at index `2 ^ c` is only guaranteed to represent the
> untruncated product when `Independent β (c + 1)` holds; `novelBasisMulXMatrix` drops that
> overflow entry.

```lean
def novelBasisMulXColumn (β : ℕ → F) (c w : ℕ) : List (ℕ × F)
```

`AdditiveNTT.Coset.novelBasisMulXMatrix` (definition, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L83))

> Column `w` gives the coefficients of `X · X_w` with indices below `2 ^ c`, dropping the
> overflow term of index `2 ^ c` in column `2 ^ c - 1`.

```lean
def novelBasisMulXMatrix (c : ℕ) (β : ℕ → F) : Matrix (Fin (2 ^ c)) (Fin (2 ^ c)) F
```

`AdditiveNTT.Coset.novelBasisMulXLin` (definition, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L87))

> Multiplication by `X` on novel-basis coefficients, truncated to `2 ^ c` terms.

```lean
def novelBasisMulXLin (c : ℕ) (β : ℕ → F) :
    (Fin (2 ^ c) → F) →ₗ[F] (Fin (2 ^ c) → F)
```

`AdditiveNTT.Coset.novelBasisMulX_eval` (theorem, [line 223](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean#L223))

> In characteristic two, if the first `c` basis elements are independent and the last
> coefficient is zero, the shifted coefficients evaluate to `x` times the original value.

```lean
theorem novelBasisMulX_eval [CharP F 2] {β : ℕ → F} {c : ℕ} (hβ : Independent β c)
    (m : Fin (2 ^ c) → F) (hm : m ⟨2 ^ c - 1, Nat.sub_lt (Nat.two_pow_pos c) Nat.one_pos⟩ = 0)
    (x : F) :
    ∑ i : Fin (2 ^ c), (novelBasisMulXMatrix c β).mulVec m i * novel β c i.val x =
      x * ∑ w : Fin (2 ^ c), m w * novel β c w.val x
```

## Depends on

- [The additive NTT over a coset, and its inverse](coset.md)

## Sources

- [CompPoly/Fields/Binary/AdditiveNTT/MulX.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Binary/AdditiveNTT/MulX.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.AdditiveNTT.MulX.json)
