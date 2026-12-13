---
catalog: module
lean: BabyBear.Fast.irreducible_X_pow_four_sub_eleven, BabyBear.Fast.instBinomial4, BabyBear.Fast.Ext4
statement: formalized
proof: formalized
---

# The degree-4 extension of BabyBear over the fast carrier

`CompPoly.Fields.BabyBear.FastExt4`, in [CompPoly/Fields/BabyBear/FastExt4.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/FastExt4.lean), by Gregor Mitscha-Baude.

> `BabyBear.Fast.Ext4` is `Montgomery.Native32.Ext4` for BabyBear and the binomial `X^4 - 11`, the
> same field as Plonky3's `BinomialExtensionField<BabyBear, 4>`. Irreducibility is the spec
> certificate `BabyBear.ext4Params_poly_irreducible`, transferred from `BabyBear.Field` to the fast
> carrier along `ringEquiv`.

`BabyBear.Fast.irreducible_X_pow_four_sub_eleven` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/FastExt4.lean#L29))

> `X^4 - 11` is irreducible over the fast carrier.

```lean
theorem irreducible_X_pow_four_sub_eleven : Irreducible (X ^ 4 - C 11 : Field[X])
```

`BabyBear.Fast.instBinomial4` (instance, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/FastExt4.lean#L36))

> BabyBear's quartic extension is `X^4 - 11`. Inlined, so that specialized code multiplies by
> `W` directly.

```lean
instance instBinomial4 : Binomial4 BabyBear.fieldSize
```

`BabyBear.Fast.Ext4` (abbreviation, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/FastExt4.lean#L41))

> The degree-4 extension of BabyBear with fast coefficients.

```lean
abbrev Ext4 : Type
```

## Depends on

- [Fast BabyBear Field](fast.md)
- [Fast quartic binomial extensions of 32-bit Montgomery fields](../montgomery/part-01/native32ext4.md)

## Proof depends on

- [The degree-4 extension of BabyBear](ext4.md)
- [Base change of extension parameters](../extension/map.md)

## Sources

- [CompPoly/Fields/BabyBear/FastExt4.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/FastExt4.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.BabyBear.FastExt4.json)
