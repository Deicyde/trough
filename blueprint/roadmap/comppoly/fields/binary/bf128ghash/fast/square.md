---
catalog: module
lean: BF128Ghash.Fast.FastBF128Ghash.toNat_square, BF128Ghash.Fast.FastBF128Ghash.square_eq_mul
statement: formalized
proof: formalized
---

# Correctness of the fast GHASH squaring

`CompPoly.Fields.Binary.BF128Ghash.Fast.Square`, in [CompPoly/Fields/Binary/BF128Ghash/Fast/Square.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Square.lean), by Quang Dao.

> This module proves that `FastBF128Ghash.square` computes the reduced carry-less square:
> `FastBF128Ghash.toNat_square` states that `FastBF128Ghash.square a` is the GHASH reduction of
> the carry-less square of `a`, so `FastBF128Ghash.square_eq_mul` holds.
>
> The proof reads the four spread half-limbs bit by bit with `BinaryField.testBit_spread32'` of
> `CompPoly.Fields.Binary.Common.Word` and compares them with
> `BinaryField.testBit_carryLessMulNat_self`.
>
> Like `CompPoly.Fields.Binary.BF128Ghash.Fast.Kernel`, the module imports no polynomial ring.

`BF128Ghash.Fast.FastBF128Ghash.toNat_square` (theorem, [line 75](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Square.lean#L75))

> `FastBF128Ghash.square` computes the GHASH reduction of the carry-less square.

```lean
theorem FastBF128Ghash.toNat_square (a : FastBF128Ghash) :
    (FastBF128Ghash.square a).toNat = ghashReduceNat (carryLessMulNat a.toNat a.toNat 128)
```

`BF128Ghash.Fast.FastBF128Ghash.square_eq_mul` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Square.lean#L80))

> Squaring agrees with multiplication.

```lean
theorem FastBF128Ghash.square_eq_mul (a : FastBF128Ghash) :
    FastBF128Ghash.square a = FastBF128Ghash.mul a a
```

## Depends on

- [Correctness of the fast GHASH multiplication kernel](kernel.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Fast/Square.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Square.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Fast.Square.json)
