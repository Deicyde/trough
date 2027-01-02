---
catalog: module
lean: Cslib.Automata.DA.FinAcc.toDetOneCounterNet, Cslib.Automata.DA.FinAcc.toDetOneCounterNet_language_eq
statement: formalized
proof: formalized
---

# Translation of Deterministic Automata into Deterministic One Counter Nets

`Cslib.Computability.Automata.DetOneCounterNet.OfDA`, in [Cslib/Computability/Automata/DetOneCounterNet/OfDA.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/OfDA.lean), by Ido Ram & Roi Tiefenbrunn.

`Cslib.Automata.DA.FinAcc.toDetOneCounterNet` (definition, [line 26](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/OfDA.lean#L26))

> `DA.FinAcc` is a special case of `DetOneCounterNet.FinAcc`.

```lean
def toDetOneCounterNet (a : DA.FinAcc State Symbol) : DetOneCounterNet.FinAcc State Symbol
```

`Cslib.Automata.DA.FinAcc.toDetOneCounterNet_language_eq` (theorem, [line 34](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/OfDA.lean#L34))

> The `DetOneCounterNet.FinAcc` constructed from a `DA.FinAcc` has the same language.

```lean
theorem toDetOneCounterNet_language_eq {a : DA.FinAcc State Symbol}
    : language a.toDetOneCounterNet = language a
```

## Depends on

- [Deterministic Automata](../da/basic.md)
- [Deterministic One Counter Net (DetOneCounterNet)](basic.md)

## Sources

- [Cslib/Computability/Automata/DetOneCounterNet/OfDA.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/OfDA.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DetOneCounterNet.OfDA.json)
