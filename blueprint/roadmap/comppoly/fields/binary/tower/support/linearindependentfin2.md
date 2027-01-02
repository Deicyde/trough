---
catalog: module
lean: linearIndependent_fin2'
statement: formalized
proof: formalized
---

# Binary Tower `Fin 2` Linear Independence

`CompPoly.Fields.Binary.Tower.Support.LinearIndependentFin2`, in [CompPoly/Fields/Binary/Tower/Support/LinearIndependentFin2.lean](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Fields/Binary/Tower/Support/LinearIndependentFin2.lean), by Quang Dao, Chung Thai Nguyen.

> Linear-independence lemmas specialized to functions indexed by `Fin 2`.

`linearIndependent_fin2'` (theorem, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Fields/Binary/Tower/Support/LinearIndependentFin2.lean#L30))

```lean
theorem linearIndependent_fin2' {f : Fin 2 → V} :
    LinearIndependent K f ↔ f 0 ≠ 0 ∧ ∀ a : K, a • f 0 ≠ f 1
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Fields/Binary/Tower/Support/LinearIndependentFin2.lean at 7f9b9477](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Fields/Binary/Tower/Support/LinearIndependentFin2.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.Tower.Support.LinearIndependentFin2.json)
