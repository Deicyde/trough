---
catalog: module
lean: Nat.mod_two_pow_xor_shiftRight_shiftLeft
statement: formalized
proof: formalized
---

# Splitting a natural number at a bit

`CompPoly.Data.Nat.BitSplit`, in [CompPoly/Data/Nat/BitSplit.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/BitSplit.lean), by Quang Dao.

> `Nat.mod_two_pow_xor_shiftRight_shiftLeft` splits a natural number at bit `k` into its low `k`
> bits and its bits from `k` upward. The module imports only Lean core, so the carry-less
> kernels can use the lemma without importing `CompPoly.Data.Nat.Bitwise`.

`Nat.mod_two_pow_xor_shiftRight_shiftLeft` (theorem, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/BitSplit.lean#L23))

> Splitting a natural number at bit `k`: its low `k` bits, exclusive-or its bits from `k`
> upward. This is `num_eq_highBits_xor_lowBits` with `%` and shifts in place of `getLowBits` and
> `getHighBits`.

```lean
theorem mod_two_pow_xor_shiftRight_shiftLeft (n k : Nat) :
    n % 2 ^ k ^^^ (n >>> k) <<< k = n
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Data/Nat/BitSplit.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/BitSplit.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Data.Nat.BitSplit.json)
