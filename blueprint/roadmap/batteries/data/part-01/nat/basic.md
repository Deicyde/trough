---
catalog: module
lean: Nat.recAuxOn, Nat.strongRec, Nat.strongRecMeasure, Nat.strongRecMeasure_eq, Nat.recDiagAux, Nat.recDiag, Nat.recDiagOn, Nat.casesDiagOn, Nat.ofBits, Nat.mkDivMod
statement: formalized
proof: formalized
---

# Nat/Basic

`Batteries.Data.Nat.Basic`, in [Batteries/Data/Nat/Basic.lean](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean), by Leonardo de Moura, Jeremy Avigad, Mario Carneiro.

`Nat.recAuxOn` (definition, [line 16](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L16))

> Recursor identical to `Nat.recOn` but uses notations `0` for `Nat.zero` and `·+1` for `Nat.succ`

```lean
protected def recAuxOn {motive : Nat → Sort _} (t : Nat) (zero : motive 0)
  (succ : ∀ n, motive n → motive (n+1)) : motive t
```

`Nat.strongRec` (definition, [line 23](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L23))

> Strong recursor for `Nat`

```lean
protected def strongRec {motive : Nat → Sort _} (ind : ∀ n, (∀ m, m < n → motive m) → motive n)
  (t : Nat) : motive t
```

`Nat.strongRecMeasure` (definition, [line 30](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L30))

> Strong recursor via a `Nat`-valued measure

```lean
def strongRecMeasure (f : α → Nat) {motive : α → Sort _}
    (ind : ∀ x, (∀ y, f y < f x → motive y) → motive x) (x : α) : motive x
```

`Nat.strongRecMeasure_eq` (theorem, [line 35](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L35))

```lean
theorem strongRecMeasure_eq (f : α → Nat) {motive : α → Sort _}
    (ind : ∀ x, (∀ y, f y < f x → motive y) → motive x) (x : α) :
    strongRecMeasure f ind x = ind x fun y _ => strongRecMeasure f ind y
```

`Nat.recDiagAux` (definition, [line 44](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L44))

> Simple diagonal recursor for `Nat`

```lean
protected def recDiagAux {motive : Nat → Nat → Sort _}
  (zero_left : ∀ n, motive 0 n)
  (zero_right : ∀ m, motive m 0)
  (succ_succ : ∀ m n, motive m n → motive (m+1) (n+1)) :
    (m n : Nat) → motive m n
```

`Nat.recDiag` (definition, [line 57](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L57))

> Diagonal recursor for `Nat`

```lean
protected def recDiag {motive : Nat → Nat → Sort _}
  (zero_zero : motive 0 0)
  (zero_succ : ∀ n, motive 0 n → motive 0 (n+1))
  (succ_zero : ∀ m, motive m 0 → motive (m+1) 0)
  (succ_succ : ∀ m n, motive m n → motive (m+1) (n+1)) :
    (m n : Nat) → motive m n
```

`Nat.recDiagOn` (definition, [line 77](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L77))

> Diagonal recursor for `Nat`

```lean
protected def recDiagOn {motive : Nat → Nat → Sort _} (m n : Nat)
  (zero_zero : motive 0 0)
  (zero_succ : ∀ n, motive 0 n → motive 0 (n+1))
  (succ_zero : ∀ m, motive m 0 → motive (m+1) 0)
  (succ_succ : ∀ m n, motive m n → motive (m+1) (n+1)) :
    motive m n
```

`Nat.casesDiagOn` (definition, [line 88](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L88))

> Diagonal recursor for `Nat`

```lean
protected def casesDiagOn {motive : Nat → Nat → Sort _} (m n : Nat)
  (zero_zero : motive 0 0)
  (zero_succ : ∀ n, motive 0 (n+1))
  (succ_zero : ∀ m, motive (m+1) 0)
  (succ_succ : ∀ m n, motive (m+1) (n+1)) :
    motive m n
```

`Nat.ofBits` (definition, [line 100](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L100))

> Construct a natural number from a sequence of bits using little endian convention.

```lean
def ofBits (f : Fin n → Bool) : Nat
```

`Nat.mkDivMod` (definition, [line 108](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean#L108))

> Compute the element of Nat with quotient `i : Nat` and remainder `j : Fin n` when
> divided by `n`.

```lean
def mkDivMod (i : Nat) {n : Nat} (j : Fin n) : Nat
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Nat/Basic.lean at 7ff8340f](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Data/Nat/Basic.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Nat.Basic.json)
