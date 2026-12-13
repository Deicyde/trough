---
catalog: module
lean: BabyBear.Fast.interpolateCosetRun
statement: formalized
proof: formalized
---

# Compiled packed coset interpolation over BabyBear

`CompPoly.Fields.BabyBear.InterpolateCoset`, in [CompPoly/Fields/BabyBear/InterpolateCoset.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/InterpolateCoset.lean), by Gregor Mitscha-Baude.

> The `PackedInterpolation` instance for BabyBear's quartic extension. Its `run` applies the generic
> `InterpolatePacked.run` at BabyBear's modulus, so the compiler specializes the loops here.
> Build with `-Knative=true` to compile them for the host CPU.

`BabyBear.Fast.interpolateCosetRun` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/InterpolateCoset.lean#L27))

> Packed coset interpolation specialized to BabyBear.

```lean
def interpolateCosetRun (logN : ℕ) (ω s : Field) (width : ℕ) (evals : ByteArray) (z : Ext4)
    (logTasks : ℕ) : Array Ext4
```

## Depends on

- [The degree-4 extension of BabyBear over the fast carrier](fastext4.md)
- [Coset interpolation over packed words](../montgomery/part-01/interpolatecosetpacked.md)

## Sources

- [CompPoly/Fields/BabyBear/InterpolateCoset.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/BabyBear/InterpolateCoset.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.BabyBear.InterpolateCoset.json)
