---
catalog: module
lean: Cslib.DetOneCounterNet.Example.S, Cslib.DetOneCounterNet.Example.anbmLang, Cslib.DetOneCounterNet.Example.anbm_not_regular, Cslib.DetOneCounterNet.Example.Q, Cslib.DetOneCounterNet.Example.anbm, Cslib.DetOneCounterNet.Example.accumulating_a, Cslib.DetOneCounterNet.Example.spending_b, Cslib.DetOneCounterNet.Example.stays_in_qa, Cslib.DetOneCounterNet.Example.cannot_go_from_qb_to_qa, Cslib.DetOneCounterNet.Example.counter_decreases_from_b, Cslib.DetOneCounterNet.Example.stays_in_qb, Cslib.DetOneCounterNet.Example.from_a_to_b, Cslib.DetOneCounterNet.Example.a_n_b_m_language
statement: formalized
proof: formalized
---

# An example result showing how DetOneCounterNets can accept a non regular language

`Cslib.Computability.Automata.DetOneCounterNet.ExampleNonRegular`, in [Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean), by Ido Ram & Roi Tiefenbrunn.

`Cslib.DetOneCounterNet.Example.S` (inductive type, [line 22](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L22))

> Define a binary alphabet for the language

```lean
inductive S
  | a
  | b
deriving DecidableEq, Repr
```

`Cslib.DetOneCounterNet.Example.anbmLang` (definition, [line 28](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L28))

> Define a simple non-regular language

```lean
def anbmLang : Language S
```

`Cslib.DetOneCounterNet.Example.anbm_not_regular` (theorem, [line 30](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L30))

```lean
theorem anbm_not_regular : ¬anbmLang.IsRegular
```

`Cslib.DetOneCounterNet.Example.Q` (inductive type, [line 60](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L60))

> Define states for the DetOneCounterNet

```lean
inductive Q
  | qa
  | qb
  | qsink
deriving DecidableEq, Repr
```

`Cslib.DetOneCounterNet.Example.anbm` (definition, [line 67](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L67))

> Define DetOneCounterNet over Q and S that accepts anbmLang

```lean
def anbm : DetOneCounterNet.FinAcc Q S
```

`Cslib.DetOneCounterNet.Example.accumulating_a` (theorem, [line 83](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L83))

```lean
theorem accumulating_a (n : Nat)
    : anbm.toNatFLTS.mtr (some (.qa, 0)) (List.replicate n .a) = some (.qa, n)
```

`Cslib.DetOneCounterNet.Example.spending_b` (theorem, [line 92](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L92))

```lean
theorem spending_b (n m : Nat) (mpos : m ≥ 1) (h : n ≥ m)
    : anbm.toNatFLTS.mtr (some (.qa, n)) (List.replicate m .b) = some (.qb, n - m)
```

`Cslib.DetOneCounterNet.Example.stays_in_qa` (theorem, [line 102](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L102))

```lean
theorem stays_in_qa
    (w : List S) (c : Nat) (h : anbm.toNatFLTS.mtr (some (.qa, 0)) w = some (.qa, c))
    : w = List.replicate c .a
```

`Cslib.DetOneCounterNet.Example.cannot_go_from_qb_to_qa` (theorem, [line 130](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L130))

```lean
theorem cannot_go_from_qb_to_qa
    (w : List S) (c c' : Nat) (h : anbm.toNatFLTS.mtr (some (.qb, c)) w = some (.qa, c'))
    : False
```

`Cslib.DetOneCounterNet.Example.counter_decreases_from_b` (theorem, [line 147](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L147))

```lean
theorem counter_decreases_from_b
    (w : List S) (q : Q) (c c' : Nat) (h : anbm.toNatFLTS.mtr (some (Q.qb, c)) w = some (q, c'))
    : c' ≤ c
```

`Cslib.DetOneCounterNet.Example.stays_in_qb` (theorem, [line 164](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L164))

```lean
theorem stays_in_qb
    (w : List S) (c c' : Nat) (h : anbm.toNatFLTS.mtr (some (.qb, c)) w = some (.qb, c'))
    : w = List.replicate (c - c') .b
```

`Cslib.DetOneCounterNet.Example.from_a_to_b` (theorem, [line 198](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L198))

```lean
theorem from_a_to_b
    (w : List S) (c : Nat) (h : anbm.toNatFLTS.mtr (some (Q.qa, 0)) w = some (Q.qb, c))
    : ∃ (w1 w2 : List S) (c' c'' : Nat),
      w = w1 ++ [.b] ++ w2 ∧ anbm.toNatFLTS.mtr (some (Q.qa, 0)) w1 = some (Q.qa, c') ∧ c' ≥ 1
        ∧ anbm.toNatFLTS.mtr (some (Q.qb, c' - 1)) w2 = some (Q.qb, c'')
```

`Cslib.DetOneCounterNet.Example.a_n_b_m_language` (theorem, [line 249](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean#L249))

```lean
theorem a_n_b_m_language : language anbm = anbmLang
```

## Depends on

- [Deterministic One Counter Net (DetOneCounterNet)](basic.md)

## Proof depends on

- [Myhill-Nerode Theorem](../../languages/myhillnerode.md)

## Sources

- [Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/ExampleNonRegular.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DetOneCounterNet.ExampleNonRegular.json)
