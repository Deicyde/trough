---
catalog: module
lean: Cslib.Algorithms.CCS.VendingMachine.Coin, Cslib.Algorithms.CCS.VendingMachine.Tea, Cslib.Algorithms.CCS.VendingMachine.Coffee, Cslib.Algorithms.CCS.VendingMachine.Constant, Cslib.Algorithms.CCS.VendingMachine.vm, Cslib.Algorithms.CCS.VendingMachine.vendingDefs, Cslib.Algorithms.CCS.VendingMachine.ltsD, Cslib.Algorithms.CCS.VendingMachine.vendingDefsND, Cslib.Algorithms.CCS.VendingMachine.ltsND, Cslib.Algorithms.CCS.VendingMachine.vm_ltsD_ltsND_not_bisim, Cslib.Algorithms.CCS.VendingMachine.vm_ltsD_ltsND_traceEq, Cslib.Algorithms.CCS.VendingMachine.modelD, Cslib.Algorithms.CCS.VendingMachine.modelND, Cslib.Algorithms.CCS.VendingMachine.choiceAfterCoin, Cslib.Algorithms.CCS.VendingMachine.vm_modelD_choiceAfterCoin, Cslib.Algorithms.CCS.VendingMachine.vm_modelND_not_choiceAfterCoin
statement: formalized
proof: formalized
---

# Milner's Vending Machine

`Cslib.Algorithms.CCS.VendingMachine`, in [Cslib/Algorithms/CCS/VendingMachine.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean), by Fabrizio Montesi.

> This file formalises Milner's vending machine example for CCS.
>
> We formalise two versions:
> - A machine with a deterministic LTS: `coin.(tea.VM + coffee.VM)`.
> - A machine with a nondeterministic LTS: `coin.tea.VM + coin.coffee.VM`.
>
> We then prove the classical example that the two are not bisimilar, although they are trace
> equivalent.
> We also show the distinction with HML: only the deterministic machine offers the choice of drink
> after a coin is inserted.

> Action names.

`Cslib.Algorithms.CCS.VendingMachine.Coin` (abbreviation, [line 36](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L36))

> Insert a coin.

```lean
abbrev Coin
```

`Cslib.Algorithms.CCS.VendingMachine.Tea` (abbreviation, [line 39](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L39))

> Tea request.

```lean
abbrev Tea
```

`Cslib.Algorithms.CCS.VendingMachine.Coffee` (abbreviation, [line 42](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L42))

> Coffee request.

```lean
abbrev Coffee
```

`Cslib.Algorithms.CCS.VendingMachine.Constant` (inductive type, [line 45](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L45))

> Constants.

```lean
inductive Constant
  | vm
```

`Cslib.Algorithms.CCS.VendingMachine.vm` (definition, [line 50](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L50))

> The vending machine process.

```lean
def vm : Process String Constant
```

> ## Deterministic vending machine

`Cslib.Algorithms.CCS.VendingMachine.vendingDefs` (definition, [line 56](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L56))

> Constant definitions: vm = coin.(tea.VM + coffee.VM)

```lean
def vendingDefs : Constant → Option (Process String Constant)
```

`Cslib.Algorithms.CCS.VendingMachine.ltsD` (abbreviation, [line 60](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L60))

> The LTS of CCS for the deterministic vending machine.

```lean
abbrev ltsD
```

> ## Nondeterministic vending machine

`Cslib.Algorithms.CCS.VendingMachine.vendingDefsND` (definition, [line 69](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L69))

> vm = coin.tea.VM + coin.coffee.VM

```lean
def vendingDefsND : Constant → Option (Process String Constant)
```

`Cslib.Algorithms.CCS.VendingMachine.ltsND` (abbreviation, [line 73](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L73))

> The LTS of CCS for the nondeterministic vending machine.

```lean
abbrev ltsND
```

`Cslib.Algorithms.CCS.VendingMachine.vm_ltsD_ltsND_not_bisim` (theorem, [line 78](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L78))

> The deterministic and nondeterministic vending machines are not bisimilar.

```lean
theorem vm_ltsD_ltsND_not_bisim : ¬(vm ~[ltsD, ltsND] vm)
```

> ## Trace equivalence of the two vending machines

`Cslib.Algorithms.CCS.VendingMachine.vm_ltsD_ltsND_traceEq` (theorem, [line 149](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L149))

> The deterministic and nondeterministic vending machines are trace equivalent.

```lean
theorem vm_ltsD_ltsND_traceEq : vm ~tr[ltsD, ltsND] vm
```

> ## HML properties of the two vending machines

`Cslib.Algorithms.CCS.VendingMachine.modelD` (definition, [line 160](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L160))

> HML model for the deterministic machine with no atomic propositions.

```lean
def modelD : HML.Model (Process String Constant) (Act String) Empty
```

`Cslib.Algorithms.CCS.VendingMachine.modelND` (definition, [line 164](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L164))

> HML model for the nondeterministic machine with no atomic propositions.

```lean
def modelND : HML.Model (Process String Constant) (Act String) Empty
```

`Cslib.Algorithms.CCS.VendingMachine.choiceAfterCoin` (definition, [line 169](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L169))

> After inserting a coin, it is possible to choose between tea and coffee.

```lean
def choiceAfterCoin : HML.Proposition (Act String) Empty
```

`Cslib.Algorithms.CCS.VendingMachine.vm_modelD_choiceAfterCoin` (theorem, [line 171](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L171))

```lean
theorem vm_modelD_choiceAfterCoin : ⇓HML[modelD,vm ⊨ choiceAfterCoin]
```

`Cslib.Algorithms.CCS.VendingMachine.vm_modelND_not_choiceAfterCoin` (theorem, [line 176](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean#L176))

```lean
theorem vm_modelND_not_choiceAfterCoin : ¬⇓HML[modelND,vm ⊨ choiceAfterCoin]
```

## Depends on

- [Semantics of CCS](../../languages/ccs/semantics.md)
- [Hennessy-Milner Logic (HML)](../../logics/hml/basic.md)

## Sources

- [Cslib/Algorithms/CCS/VendingMachine.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Algorithms/CCS/VendingMachine.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Algorithms.CCS.VendingMachine.json)
