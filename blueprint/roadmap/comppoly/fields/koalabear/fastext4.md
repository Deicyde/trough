---
catalog: module
lean: KoalaBear.Fast.irreducible_X_pow_four_sub_three, KoalaBear.Fast.instBinomial4, KoalaBear.Fast.Ext4, KoalaBear.Fast.Ext4.ringEquivZMod
statement: formalized
proof: formalized
---

# The degree-4 extension of KoalaBear over the fast carrier

`CompPoly.Fields.KoalaBear.FastExt4`, in [CompPoly/Fields/KoalaBear/FastExt4.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt4.lean), by Gregor Mitscha-Baude.

> `KoalaBear.Fast.Ext4` is `Montgomery.Native32.Ext4` for KoalaBear and the binomial `X^4 - 3`, the
> same field as Plonky3's `BinomialExtensionField<KoalaBear, 4>`. Multiplication by `W = 3` is
> `x + x + x`. Irreducibility is the spec certificate `KoalaBear.ext4Params_poly_irreducible`,
> transferred from `KoalaBear.Field` to the fast carrier along `ringEquiv`.

`KoalaBear.Fast.irreducible_X_pow_four_sub_three` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt4.lean#L29))

> `X^4 - 3` is irreducible over the fast carrier.

```lean
theorem irreducible_X_pow_four_sub_three : Irreducible (X ^ 4 - C 3 : Field[X])
```

`KoalaBear.Fast.instBinomial4` (instance, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt4.lean#L36))

> KoalaBear's quartic extension is `X^4 - 3`. Inlined, so that specialized code multiplies by
> `W` directly.

```lean
instance instBinomial4 : Binomial4 KoalaBear.fieldSize
```

`KoalaBear.Fast.Ext4` (abbreviation, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt4.lean#L43))

> The degree-4 extension of KoalaBear with fast coefficients.

```lean
abbrev Ext4 : Type
```

`KoalaBear.Fast.Ext4.ringEquivZMod` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt4.lean#L46))

> The fast quartic extension is isomorphic to the quartic extension over `KoalaBear.Field`.

```lean
noncomputable def Ext4.ringEquivZMod : Ext4 ≃+* KoalaBear.Ext4
```

## Depends on

- [Base change of extension parameters](../extension/map.md)
- [The degree-4 extension of KoalaBear](ext4.md)
- [Fast KoalaBear Field](fast.md)
- [Fast quartic binomial extensions of 32-bit Montgomery fields](../montgomery/part-01/native32ext4.md)

## Sources

- [CompPoly/Fields/KoalaBear/FastExt4.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt4.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.KoalaBear.FastExt4.json)
