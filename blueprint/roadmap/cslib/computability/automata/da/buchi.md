---
catalog: module
lean: Cslib.Automata.DA.buchi_eq_finAcc_omegaLim
statement: formalized
proof: formalized
---

# Deterministic Buchi automata

`Cslib.Computability.Automata.DA.Buchi`, in [Cslib/Computability/Automata/DA/Buchi.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DA/Buchi.lean), by Ching-Tsun Chou.

`Cslib.Automata.DA.buchi_eq_finAcc_omegaLim` (theorem, [line 26](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DA/Buchi.lean#L26))

> The ω-language accepted by a deterministic Buchi automaton is the ω-limit
> of the language accepted by the same automaton.

```lean
theorem buchi_eq_finAcc_omegaLim {da : DA State Symbol} {acc : Set State} :
    language (Buchi.mk da acc) = (language (FinAcc.mk da acc))↗ω
```

## Depends on

- [Deterministic Automata](basic.md)

## Sources

- [Cslib/Computability/Automata/DA/Buchi.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DA/Buchi.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DA.Buchi.json)
