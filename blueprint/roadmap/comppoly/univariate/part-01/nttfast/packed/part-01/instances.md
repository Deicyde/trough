---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.runKoalaBear, CompPoly.CPolynomial.NTTFast.Packed.cosetLdeKoalaBear, CompPoly.CPolynomial.NTTFast.Packed.runBabyBear, CompPoly.CPolynomial.NTTFast.Packed.cosetLdeBabyBear
statement: formalized
proof: formalized
---

# Compiled packed transforms of the 32-bit Montgomery fields

`CompPoly.Univariate.NTTFast.Packed.Instances`, in [CompPoly/Univariate/NTTFast/Packed/Instances.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Instances.lean), by Gregor Mitscha-Baude.

> `PackedNTT` and `PackedCosetLde` instances for KoalaBear and BabyBear. Each sets `run` to a
> definition applying the generic `Native.run` or `Native.cosetLde` at the field's modulus, so the
> compiler specializes the kernels here, with the field's constants as immediates, and this module
> belongs to the CPU-targeted `CompPolyPackedNative` library.

`CompPoly.CPolynomial.NTTFast.Packed.runKoalaBear` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Instances.lean#L27))

> The packed transform specialized to KoalaBear.

```lean
def runKoalaBear (tw : Array ByteArray) (logN : Nat) (parallel : Bool) (nInv : UInt32)
    (inverse : Bool) (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.cosetLdeKoalaBear` (definition, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Instances.lean#L36))

> The batched coset LDE specialized to KoalaBear.

```lean
def cosetLdeKoalaBear (P : LdePlan KoalaBear.fieldSize) (w : Nat) (ms : Array ByteArray) :
    Array ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.runBabyBear` (definition, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Instances.lean#L45))

> The packed transform specialized to BabyBear.

```lean
def runBabyBear (tw : Array ByteArray) (logN : Nat) (parallel : Bool) (nInv : UInt32)
    (inverse : Bool) (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.cosetLdeBabyBear` (definition, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Instances.lean#L54))

> The batched coset LDE specialized to BabyBear.

```lean
def cosetLdeBabyBear (P : LdePlan BabyBear.fieldSize) (w : Nat) (ms : Array ByteArray) :
    Array ByteArray
```

## Depends on

- [Fast BabyBear Field](../../../../../fields/babybear/fast.md)
- [Fast KoalaBear Field](../../../../../fields/koalabear/fast.md)
- [Batched coset low-degree extension over packed words](cosetlde.md)
- [Proved parallel transforms with packed native storage](../part-02/plan.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Instances.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Instances.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Instances.json)
