---
catalog: module
lean: Fin.foldl_assoc, Fin.foldr_assoc, Fin.val_clamp, Fin.coe_clamp, Fin.sum_zero, Fin.sum_succ, Fin.sum_eq_sum_map_finRange, Fin.prod_zero, Fin.prod_succ, Fin.prod_eq_prod_map_finRange, Fin.countP_zero, Fin.countP_one, Fin.countP_succ, Fin.countP_eq_countP_map_finRange, Fin.countP_le, Fin.findSome?_zero, Fin.findSome?_one, Fin.findSome?_succ, Fin.findSome?_succ_of_some, Fin.findSome?_succ_of_isSome, Fin.findSome?_succ_of_none, Fin.findSome?_succ_of_isNone, Fin.findSome?_eq_some_iff, Fin.findSome?_eq_none_iff, Fin.isNone_findSome?_iff, Fin.isSome_findSome?_iff, Fin.exists_minimal_of_findSome?_eq_some, Fin.exists_eq_some_of_findSome?_eq_some, Fin.eq_none_of_findSome?_eq_none, Fin.exists_isSome_of_isSome_findSome?, Fin.isNone_of_isNone_findSome?, Fin.isSome_findSome?_of_isSome, Fin.map_findSome?, Fin.findSome?_guard, Fin.bind_findSome?_guard_isSome, Fin.findSome?_eq_findSome?_finRange, Fin.findSome?_rev, Fin.findSomeRev?_rev, Fin.findSomeRev?_zero, Fin.findSomeRev?_one, Fin.findSomeRev?_succ, Fin.findSomeRev?_eq_some_iff, Fin.findSomeRev?_eq_none_iff, Fin.isNone_findSomeRev?_iff, Fin.isSome_findSomeRev?_iff, Fin.exists_minimal_of_findSomeRev?_eq_some, Fin.exists_eq_some_of_findSomeRev?_eq_some, Fin.eq_none_of_findSomeRev?_eq_none, Fin.exists_isSome_of_isSome_findSomeRev?, Fin.isNone_of_isNone_findSomeRev?, Fin.isSome_findSomeRev?_of_isSome, Fin.map_findSomeRev?, Fin.findSomeRev?_guard, Fin.bind_findSomeRev?_guard_isSome, Fin.find?_zero, Fin.find?_one, Fin.find?_succ, Fin.find?_eq_some_iff, Fin.isSome_find?_iff, Fin.find?_eq_none_iff, Fin.isNone_find?_iff, Fin.eq_true_of_find?_eq_some, Fin.eq_false_of_find?_eq_some_of_lt, Fin.eq_false_of_find?_eq_none, Fin.exists_eq_true_of_isSome_find?, Fin.eq_false_of_isNone_find?, Fin.isSome_find?_of_eq_true, Fin.get_find?_eq_true, Fin.get_find?_minimal, Fin.bind_find?_isSome, Fin.find?_eq_find?_finRange, Fin.exists_eq_true_iff_exists_minimal_eq_true, Fin.exists_iff_exists_minimal, Fin.find?_rev, Fin.map_rev_findRev?, Fin.findRev?_zero, Fin.findRev?_succ, Fin.findRev?_one, Fin.findRev?_eq_some_iff, Fin.findRev?_eq_none_iff, Fin.isSome_findRev?_iff, Fin.isNone_findRev?_iff, Fin.eq_true_of_findRev?_eq_some, Fin.eq_false_of_findRev?_eq_some_of_lt, Fin.eq_false_of_findRev?_eq_none, Fin.exists_eq_true_of_isSome_findRev?, Fin.eq_false_of_isNone_findRev?, Fin.isSome_findRev?_of_eq_true, Fin.get_findRev?_eq_true, Fin.get_findRev?_maximal, Fin.exists_eq_true_iff_exists_maximal_eq_true, Fin.exists_iff_exists_maximal, Fin.bind_findRev?_isSome, Fin.findRev?_rev, Fin.map_rev_find?, Fin.find?_le_findRev?, Fin.find?_eq_findRev?_iff, Fin.coe_divNat, Fin.coe_modNat, Fin.coe_mkDivMod, Fin.ext_divNat_modNat, Fin.ext_divNat_modNat_iff, Fin.lt_divNat_modNat_iff, Fin.le_divNat_modNat_iff, Fin.divNat_mkDivMod, Fin.modNat_mkDivMod, Fin.mkDivMod_divNat_modNat, Fin.divNat_mkDivMod_modNat, Fin.mkDivMod_inj, Fin.mkDivMod_lt_mkDivMod_iff, Fin.mkDivMod_le_mkDivMod_iff
statement: formalized
proof: formalized
---

# Fin/Lemmas

`Batteries.Data.Fin.Lemmas`, in [Batteries/Data/Fin/Lemmas.lean](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean), by Mario Carneiro.

> ### rev

> ### foldl/foldr

`Fin.foldl_assoc` (theorem, [line 25](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L25))

```lean
theorem foldl_assoc {op : α → α → α} [ha : Std.Associative op] {f : Fin n → α} {a₁ a₂} :
    foldl n (fun x i => op x (f i)) (op a₁ a₂) = op a₁ (foldl n (fun x i => op x (f i)) a₂)
```

`Fin.foldr_assoc` (theorem, [line 31](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L31))

```lean
theorem foldr_assoc {op : α → α → α} [ha : Std.Associative op] {f : Fin n → α} {a₁ a₂} :
    foldr n (fun i x => op (f i) x) (op a₁ a₂) = op (foldr n (fun i x => op (f i) x) a₁) a₂
```

> ### clamp

`Fin.val_clamp` (theorem, [line 39](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L39))

```lean
theorem val_clamp (n m : Nat) : (clamp n m : Nat) = min n m
```

`Fin.coe_clamp` (alias, [line 41](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L41))

```lean
alias coe_clamp
```

> ### sum

`Fin.sum_zero` (theorem, [line 46](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L46))

```lean
theorem sum_zero [Zero α] [Add α] (x : Fin 0 → α) :
    Fin.sum x = 0
```

`Fin.sum_succ` (theorem, [line 50](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L50))

```lean
theorem sum_succ [Zero α] [Add α] (x : Fin (n + 1) → α) :
    Fin.sum x = x 0 + Fin.sum (x ·.succ)
```

`Fin.sum_eq_sum_map_finRange` (theorem, [line 55](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L55))

```lean
theorem sum_eq_sum_map_finRange [Zero α] [Add α] (x : Fin n → α) :
    Fin.sum x = (List.finRange n |>.map x).sum
```

> ### prod

`Fin.prod_zero` (theorem, [line 62](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L62))

```lean
theorem prod_zero [One α] [Mul α] (x : Fin 0 → α) :
    Fin.prod x = 1
```

`Fin.prod_succ` (theorem, [line 66](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L66))

```lean
theorem prod_succ [One α] [Mul α] (x : Fin (n + 1) → α) :
    Fin.prod x = x 0 * Fin.prod (x ·.succ)
```

`Fin.prod_eq_prod_map_finRange` (theorem, [line 71](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L71))

```lean
theorem prod_eq_prod_map_finRange [One α] [Mul α] (x : Fin n → α) :
    Fin.prod x = (List.finRange n |>.map x).prod
```

> ### countP

`Fin.countP_zero` (theorem, [line 77](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L77))

```lean
theorem countP_zero (p : Fin 0 → Bool) : Fin.countP p = 0
```

`Fin.countP_one` (theorem, [line 80](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L80))

```lean
theorem countP_one (p : Fin 1 → Bool) : Fin.countP p = (p 0).toNat
```

`Fin.countP_succ` (theorem, [line 83](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L83))

```lean
theorem countP_succ (p : Fin (n + 1) → Bool) :
    Fin.countP p = (p 0).toNat + Fin.countP (p ·.succ)
```

`Fin.countP_eq_countP_map_finRange` (theorem, [line 88](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L88))

```lean
theorem countP_eq_countP_map_finRange (x : Fin n → Bool) :
    Fin.countP x = (List.finRange n).countP x
```

`Fin.countP_le` (theorem, [line 96](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L96))

```lean
theorem countP_le (p : Fin n → Bool) : Fin.countP p ≤ n
```

> ### findSome?

`Fin.findSome?_zero` (theorem, [line 106](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L106))

```lean
theorem findSome?_zero {f : Fin 0 → Option α} : findSome? f = none
```

`Fin.findSome?_one` (theorem, [line 108](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L108))

```lean
theorem findSome?_one {f : Fin 1 → Option α} : findSome? f = f 0
```

`Fin.findSome?_succ` (theorem, [line 111](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L111))

```lean
theorem findSome?_succ {f : Fin (n+1) → Option α} :
    findSome? f = (f 0).or (findSome? (f ·.succ))
```

`Fin.findSome?_succ_of_some` (theorem, [line 116](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L116))

```lean
theorem findSome?_succ_of_some {f : Fin (n+1) → Option α} (h : f 0 = some x) :
    findSome? f = some x
```

`Fin.findSome?_succ_of_isSome` (theorem, [line 119](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L119))

```lean
theorem findSome?_succ_of_isSome {f : Fin (n+1) → Option α} (h : (f 0).isSome) :
    findSome? f = f 0
```

`Fin.findSome?_succ_of_none` (theorem, [line 122](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L122))

```lean
theorem findSome?_succ_of_none {f : Fin (n+1) → Option α} (h : f 0 = none) :
    findSome? f = findSome? (f ·.succ)
```

`Fin.findSome?_succ_of_isNone` (theorem, [line 125](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L125))

```lean
theorem findSome?_succ_of_isNone {f : Fin (n+1) → Option α} (h : (f 0).isNone) :
    findSome? f = findSome? (f ·.succ)
```

`Fin.findSome?_eq_some_iff` (theorem, [line 129](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L129))

```lean
theorem findSome?_eq_some_iff {f : Fin n → Option α} :
    findSome? f = some a ↔ ∃ i, f i = some a ∧ ∀ j < i, f j = none
```

`Fin.findSome?_eq_none_iff` (theorem, [line 139](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L139))

```lean
theorem findSome?_eq_none_iff {f : Fin n → Option α} :
    findSome? f = none ↔ ∀ i, f i = none
```

`Fin.isNone_findSome?_iff` (theorem, [line 145](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L145))

```lean
theorem isNone_findSome?_iff {f : Fin n → Option α} :
    (findSome? f).isNone ↔ ∀ i, (f i).isNone
```

`Fin.isSome_findSome?_iff` (theorem, [line 148](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L148))

```lean
theorem isSome_findSome?_iff {f : Fin n → Option α} :
    (findSome? f).isSome ↔ ∃ i, (f i).isSome
```

`Fin.exists_minimal_of_findSome?_eq_some` (theorem, [line 152](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L152))

```lean
theorem exists_minimal_of_findSome?_eq_some {f : Fin n → Option α}
    (h : findSome? f = some x) : ∃ i, f i = some x ∧ ∀ j < i, f j = none
```

`Fin.exists_eq_some_of_findSome?_eq_some` (theorem, [line 156](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L156))

```lean
theorem exists_eq_some_of_findSome?_eq_some {f : Fin n → Option α}
    (h : findSome? f = some x) : ∃ i, f i = some x
```

`Fin.eq_none_of_findSome?_eq_none` (theorem, [line 159](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L159))

```lean
theorem eq_none_of_findSome?_eq_none {f : Fin n → Option α} (h : findSome? f = none) (i) :
    f i = none
```

`Fin.exists_isSome_of_isSome_findSome?` (theorem, [line 162](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L162))

```lean
theorem exists_isSome_of_isSome_findSome? {f : Fin n → Option α} (h : (findSome? f).isSome) :
    ∃ i, (f i).isSome
```

`Fin.isNone_of_isNone_findSome?` (theorem, [line 165](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L165))

```lean
theorem isNone_of_isNone_findSome? {f : Fin n → Option α} (h : (findSome? f).isNone) :
    (f i).isNone
```

`Fin.isSome_findSome?_of_isSome` (theorem, [line 168](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L168))

```lean
theorem isSome_findSome?_of_isSome {f : Fin n → Option α} (h : (f i).isSome) :
    (findSome? f).isSome
```

`Fin.map_findSome?` (theorem, [line 171](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L171))

```lean
theorem map_findSome? (f : Fin n → Option α) (g : α → β) :
    (findSome? f).map g = findSome? (Option.map g <| f ·)
```

`Fin.findSome?_guard` (theorem, [line 177](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L177))

```lean
theorem findSome?_guard {p : Fin n → Bool} : findSome? (Option.guard p) = find? p
```

`Fin.bind_findSome?_guard_isSome` (theorem, [line 179](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L179))

```lean
theorem bind_findSome?_guard_isSome {f : Fin n → Option α} :
    (findSome? (Option.guard fun i => (f i).isSome)).bind f = findSome? f
```

`Fin.findSome?_eq_findSome?_finRange` (theorem, [line 188](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L188))

```lean
theorem findSome?_eq_findSome?_finRange (f : Fin n → Option α) :
    findSome? f = (List.finRange n).findSome? f
```

> ### findSomeRev?

`Fin.findSome?_rev` (theorem, [line 199](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L199))

```lean
theorem findSome?_rev {f : Fin n → Option α} : findSome? (f ·.rev) = findSomeRev? f
```

`Fin.findSomeRev?_rev` (theorem, [line 202](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L202))

```lean
theorem findSomeRev?_rev {f : Fin n → Option α} :
    findSomeRev? (f ·.rev) = findSome? f
```

`Fin.findSomeRev?_zero` (theorem, [line 205](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L205))

```lean
theorem findSomeRev?_zero {f : Fin 0 → Option α} : findSomeRev? f = none
```

`Fin.findSomeRev?_one` (theorem, [line 208](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L208))

```lean
theorem findSomeRev?_one {f : Fin 1 → Option α} : findSomeRev? f = f 0
```

`Fin.findSomeRev?_succ` (theorem, [line 211](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L211))

```lean
theorem findSomeRev?_succ {f : Fin (n+1) → Option α} :
    findSomeRev? f = (f (last n)).or (findSomeRev? fun i => f i.castSucc)
```

`Fin.findSomeRev?_eq_some_iff` (theorem, [line 217](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L217))

```lean
theorem findSomeRev?_eq_some_iff {f : Fin n → Option α} :
    findSomeRev? f = some a ↔ ∃ i, f i = some a ∧ ∀ j, i < j → f j = none
```

`Fin.findSomeRev?_eq_none_iff` (theorem, [line 222](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L222))

```lean
theorem findSomeRev?_eq_none_iff {f : Fin n → Option α} :
    findSomeRev? f = none ↔ ∀ i, f i = none
```

`Fin.isNone_findSomeRev?_iff` (theorem, [line 226](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L226))

```lean
theorem isNone_findSomeRev?_iff {f : Fin n → Option α} :
    (findSomeRev? f).isNone ↔ ∀ i, (f i).isNone
```

`Fin.isSome_findSomeRev?_iff` (theorem, [line 229](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L229))

```lean
theorem isSome_findSomeRev?_iff {f : Fin n → Option α} :
    (findSomeRev? f).isSome ↔ ∃ i, (f i).isSome
```

`Fin.exists_minimal_of_findSomeRev?_eq_some` (theorem, [line 233](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L233))

```lean
theorem exists_minimal_of_findSomeRev?_eq_some {f : Fin n → Option α}
    (h : findSomeRev? f = some x) : ∃ i, f i = some x ∧ ∀ j, i < j → f j = none
```

`Fin.exists_eq_some_of_findSomeRev?_eq_some` (theorem, [line 237](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L237))

```lean
theorem exists_eq_some_of_findSomeRev?_eq_some {f : Fin n → Option α}
    (h : findSomeRev? f = some x) : ∃ i, f i = some x
```

`Fin.eq_none_of_findSomeRev?_eq_none` (theorem, [line 240](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L240))

```lean
theorem eq_none_of_findSomeRev?_eq_none {f : Fin n → Option α} (h : findSomeRev? f = none) (i) :
    f i = none
```

`Fin.exists_isSome_of_isSome_findSomeRev?` (theorem, [line 243](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L243))

```lean
theorem exists_isSome_of_isSome_findSomeRev? {f : Fin n → Option α} (h : (findSomeRev? f).isSome) :
    ∃ i, (f i).isSome
```

`Fin.isNone_of_isNone_findSomeRev?` (theorem, [line 246](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L246))

```lean
theorem isNone_of_isNone_findSomeRev? {f : Fin n → Option α} (h : (findSomeRev? f).isNone) :
    (f i).isNone
```

`Fin.isSome_findSomeRev?_of_isSome` (theorem, [line 249](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L249))

```lean
theorem isSome_findSomeRev?_of_isSome {f : Fin n → Option α} (h : (f i).isSome) :
    (findSomeRev? f).isSome
```

`Fin.map_findSomeRev?` (theorem, [line 252](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L252))

```lean
theorem map_findSomeRev? (f : Fin n → Option α) (g : α → β) :
    (findSomeRev? f).map g = findSomeRev? (Option.map g <| f ·)
```

`Fin.findSomeRev?_guard` (theorem, [line 259](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L259))

```lean
theorem findSomeRev?_guard {p : Fin n → Bool} : findSomeRev? (Option.guard p) = findRev? p
```

`Fin.bind_findSomeRev?_guard_isSome` (theorem, [line 261](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L261))

```lean
theorem bind_findSomeRev?_guard_isSome {f : Fin n → Option α} :
    (findSomeRev? (Option.guard fun i => (f i).isSome)).bind f = findSomeRev? f
```

> ### find?

`Fin.find?_zero` (theorem, [line 271](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L271))

```lean
theorem find?_zero {p : Fin 0 → Bool} : find? p = none
```

`Fin.find?_one` (theorem, [line 273](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L273))

```lean
theorem find?_one {p : Fin 1 → Bool} : find? p = if p 0 then some 0 else none
```

`Fin.find?_succ` (theorem, [line 276](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L276))

```lean
theorem find?_succ {p : Fin (n+1) → Bool} :
    find? p = if p 0 then some 0 else (find? (p ·.succ)).map Fin.succ
```

`Fin.find?_eq_some_iff` (theorem, [line 282](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L282))

```lean
theorem find?_eq_some_iff {p : Fin n → Bool} :
    find? p = some i ↔ p i ∧ ∀ j, j < i → p j = false
```

`Fin.isSome_find?_iff` (theorem, [line 285](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L285))

```lean
theorem isSome_find?_iff {p : Fin n → Bool} :
    (find? p).isSome ↔ ∃ i, p i
```

`Fin.find?_eq_none_iff` (theorem, [line 289](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L289))

```lean
theorem find?_eq_none_iff {p : Fin n → Bool} : find? p = none ↔ ∀ i, p i = false
```

`Fin.isNone_find?_iff` (theorem, [line 291](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L291))

```lean
theorem isNone_find?_iff {p : Fin n → Bool} : (find? p).isNone ↔ ∀ i, p i = false
```

`Fin.eq_true_of_find?_eq_some` (theorem, [line 293](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L293))

```lean
theorem eq_true_of_find?_eq_some {p : Fin n → Bool} (h : find? p = some i) : p i
```

`Fin.eq_false_of_find?_eq_some_of_lt` (theorem, [line 296](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L296))

```lean
theorem eq_false_of_find?_eq_some_of_lt {p : Fin n → Bool} (h : find? p = some i) :
    ∀ j < i, p j = false
```

`Fin.eq_false_of_find?_eq_none` (theorem, [line 299](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L299))

```lean
theorem eq_false_of_find?_eq_none {p : Fin n → Bool} (h : find? p = none) (i) :
    p i = false
```

`Fin.exists_eq_true_of_isSome_find?` (theorem, [line 302](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L302))

```lean
theorem exists_eq_true_of_isSome_find? {p : Fin n → Bool} (h : (find? p).isSome) :
    ∃ i, p i
```

`Fin.eq_false_of_isNone_find?` (theorem, [line 305](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L305))

```lean
theorem eq_false_of_isNone_find? {p : Fin n → Bool} (h : (find? p).isNone) : p i = false
```

`Fin.isSome_find?_of_eq_true` (theorem, [line 308](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L308))

```lean
theorem isSome_find?_of_eq_true {p : Fin n → Bool} (h : p i) :
    (find? p).isSome
```

`Fin.get_find?_eq_true` (theorem, [line 311](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L311))

```lean
theorem get_find?_eq_true {p : Fin n → Bool} (h : (find? p).isSome) : p ((find? p).get h)
```

`Fin.get_find?_minimal` (theorem, [line 314](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L314))

```lean
theorem get_find?_minimal {p : Fin n → Bool} (h : (find? p).isSome) :
    ∀ j, j < (find? p).get h → p j = false
```

`Fin.bind_find?_isSome` (theorem, [line 318](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L318))

```lean
theorem bind_find?_isSome {f : Fin n → Option α} :
    (find? (fun i => (f i).isSome)).bind f = findSome? f
```

`Fin.find?_eq_find?_finRange` (theorem, [line 321](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L321))

```lean
theorem find?_eq_find?_finRange {p : Fin n → Bool} : find? p = (List.finRange n).find? p
```

`Fin.exists_eq_true_iff_exists_minimal_eq_true` (theorem, [line 324](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L324))

```lean
theorem exists_eq_true_iff_exists_minimal_eq_true (p : Fin n → Bool):
    (∃ i, p i) ↔ ∃ i, p i ∧ ∀ j < i, p j = false
```

`Fin.exists_iff_exists_minimal` (theorem, [line 327](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L327))

```lean
theorem exists_iff_exists_minimal (p : Fin n → Prop) [DecidablePred p] :
    (∃ i, p i) ↔ ∃ i, p i ∧ ∀ j < i, ¬ p j
```

`Fin.find?_rev` (theorem, [line 330](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L330))

```lean
theorem find?_rev {p : Fin n → Bool} : find? (p ·.rev) = (findRev? p).map rev
```

`Fin.map_rev_findRev?` (theorem, [line 333](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L333))

```lean
theorem map_rev_findRev? {p : Fin n → Bool} : (findRev? (p ·.rev)).map rev = find? p
```

> ### findRev?

`Fin.findRev?_zero` (theorem, [line 338](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L338))

```lean
theorem findRev?_zero {p : Fin 0 → Bool} : findRev? p = none
```

`Fin.findRev?_succ` (theorem, [line 340](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L340))

```lean
theorem findRev?_succ {p : Fin (n+1) → Bool} :
    findRev? p = if p (last n) then some (last n)
    else (findRev? fun i => p i.castSucc).map Fin.castSucc
```

`Fin.findRev?_one` (theorem, [line 346](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L346))

```lean
theorem findRev?_one {p : Fin 1 → Bool} : findRev? p = if p 0 then some 0 else none
```

`Fin.findRev?_eq_some_iff` (theorem, [line 350](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L350))

```lean
theorem findRev?_eq_some_iff {p : Fin n → Bool} :
    findRev? p = some i ↔ p i ∧ ∀ j, i < j → p j = false
```

`Fin.findRev?_eq_none_iff` (theorem, [line 354](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L354))

```lean
theorem findRev?_eq_none_iff {p : Fin n → Bool} : findRev? p = none ↔ ∀ i, p i = false
```

`Fin.isSome_findRev?_iff` (theorem, [line 356](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L356))

```lean
theorem isSome_findRev?_iff {p : Fin n → Bool} :
    (findRev? p).isSome ↔ ∃ i, p i
```

`Fin.isNone_findRev?_iff` (theorem, [line 359](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L359))

```lean
theorem isNone_findRev?_iff {p : Fin n → Bool} : (findRev? p).isNone ↔ ∀ i, p i = false
```

`Fin.eq_true_of_findRev?_eq_some` (theorem, [line 361](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L361))

```lean
theorem eq_true_of_findRev?_eq_some {p : Fin n → Bool} (h : findRev? p = some i) : p i
```

`Fin.eq_false_of_findRev?_eq_some_of_lt` (theorem, [line 364](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L364))

```lean
theorem eq_false_of_findRev?_eq_some_of_lt {p : Fin n → Bool} (h : findRev? p = some i) :
    ∀ j, i < j → p j = false
```

`Fin.eq_false_of_findRev?_eq_none` (theorem, [line 367](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L367))

```lean
theorem eq_false_of_findRev?_eq_none {p : Fin n → Bool} (h : findRev? p = none) (i) :
    p i = false
```

`Fin.exists_eq_true_of_isSome_findRev?` (theorem, [line 370](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L370))

```lean
theorem exists_eq_true_of_isSome_findRev? {p : Fin n → Bool} (h : (findRev? p).isSome) :
    ∃ i, p i
```

`Fin.eq_false_of_isNone_findRev?` (theorem, [line 373](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L373))

```lean
theorem eq_false_of_isNone_findRev? {p : Fin n → Bool} (h : (findRev? p).isNone) : p i = false
```

`Fin.isSome_findRev?_of_eq_true` (theorem, [line 376](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L376))

```lean
theorem isSome_findRev?_of_eq_true {p : Fin n → Bool} (h : p i) :
    (findRev? p).isSome
```

`Fin.get_findRev?_eq_true` (theorem, [line 379](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L379))

```lean
theorem get_findRev?_eq_true {p : Fin n → Bool} (h : (findRev? p).isSome) :
    p ((findRev? p).get h)
```

`Fin.get_findRev?_maximal` (theorem, [line 382](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L382))

```lean
theorem get_findRev?_maximal {p : Fin n → Bool} (h : (findRev? p).isSome) :
    ∀ j, (findRev? p).get h < j → p j = false
```

`Fin.exists_eq_true_iff_exists_maximal_eq_true` (theorem, [line 386](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L386))

```lean
theorem exists_eq_true_iff_exists_maximal_eq_true (p : Fin n → Bool):
    (∃ i, p i) ↔ ∃ i, p i ∧ ∀ j , i < j → p j = false
```

`Fin.exists_iff_exists_maximal` (theorem, [line 389](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L389))

```lean
theorem exists_iff_exists_maximal (p : Fin n → Prop) [DecidablePred p] :
    (∃ i, p i) ↔ ∃ i, p i ∧ ∀ j, i < j → ¬ p j
```

`Fin.bind_findRev?_isSome` (theorem, [line 392](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L392))

```lean
theorem bind_findRev?_isSome {f : Fin n → Option α} :
    (findRev? (fun i => (f i).isSome)).bind f = findSomeRev? f
```

`Fin.findRev?_rev` (theorem, [line 395](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L395))

```lean
theorem findRev?_rev {p : Fin n → Bool} : findRev? (p ·.rev) = (find? p).map rev
```

`Fin.map_rev_find?` (theorem, [line 398](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L398))

```lean
theorem map_rev_find? {p : Fin n → Bool} : (find? (p ·.rev)).map rev = findRev? p
```

`Fin.find?_le_findRev?` (theorem, [line 401](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L401))

```lean
theorem find?_le_findRev? {p : Fin n → Bool} : find? p ≤ findRev? p
```

`Fin.find?_eq_findRev?_iff` (theorem, [line 404](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L404))

```lean
theorem find?_eq_findRev?_iff {p : Fin n → Bool} : find? p = findRev? p ↔
    ∀ i j, p i = true → p j = true → i = j
```

> ### divNat / modNat / mkDivMod

`Fin.coe_divNat` (theorem, [line 410](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L410))

```lean
theorem coe_divNat (i : Fin (m * n)) : (i.divNat : Nat) = i / n
```

`Fin.coe_modNat` (theorem, [line 412](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L412))

```lean
theorem coe_modNat (i : Fin (m * n)) : (i.modNat : Nat) = i % n
```

`Fin.coe_mkDivMod` (theorem, [line 414](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L414))

```lean
theorem coe_mkDivMod (i : Fin m) (j : Fin n) :
    (mkDivMod i j : Nat) = i.val.mkDivMod j
```

`Fin.ext_divNat_modNat` (theorem, [line 417](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L417))

```lean
theorem ext_divNat_modNat {a b : Fin (m * n)} (h0 : a.divNat = b.divNat)
    (h1 : a.modNat = b.modNat) : a = b
```

`Fin.ext_divNat_modNat_iff` (theorem, [line 421](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L421))

```lean
theorem ext_divNat_modNat_iff {a b : Fin (m * n)} :
    a = b ↔ a.divNat = b.divNat ∧ a.modNat = b.modNat
```

`Fin.lt_divNat_modNat_iff` (theorem, [line 425](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L425))

```lean
theorem lt_divNat_modNat_iff {a b : Fin (m * n)} :
    a < b ↔ a.divNat < b.divNat ∨ a.divNat = b.divNat ∧ a.modNat < b.modNat
```

`Fin.le_divNat_modNat_iff` (theorem, [line 429](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L429))

```lean
theorem le_divNat_modNat_iff {a b : Fin (m * n)} :
    a ≤ b ↔ a.divNat < b.divNat ∨ a.divNat = b.divNat ∧ a.modNat ≤ b.modNat
```

`Fin.divNat_mkDivMod` (theorem, [line 433](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L433))

```lean
theorem divNat_mkDivMod (i : Fin m) (j : Fin n) : (mkDivMod i j).divNat = i
```

`Fin.modNat_mkDivMod` (theorem, [line 436](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L436))

```lean
theorem modNat_mkDivMod (i : Fin m) (j : Fin n) : (mkDivMod i j).modNat = j
```

`Fin.mkDivMod_divNat_modNat` (theorem, [line 439](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L439))

```lean
theorem mkDivMod_divNat_modNat (k : Fin (m * n)) :
    k.divNat.mkDivMod k.modNat = k
```

`Fin.divNat_mkDivMod_modNat` (alias, [line 443](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L443))

```lean
alias divNat_mkDivMod_modNat
```

`Fin.mkDivMod_inj` (theorem, [line 445](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L445))

```lean
theorem mkDivMod_inj {i₁ i₂ : Fin m} {j₁ j₂ : Fin n} :
    mkDivMod i₁ j₁ = mkDivMod i₂ j₂ ↔ i₁ = i₂ ∧ j₁ = j₂
```

`Fin.mkDivMod_lt_mkDivMod_iff` (theorem, [line 449](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L449))

```lean
theorem mkDivMod_lt_mkDivMod_iff {i₁ i₂ : Fin m} {j₁ j₂ : Fin n} :
    mkDivMod i₁ j₁ < mkDivMod i₂ j₂ ↔ i₁ < i₂ ∨ i₁ = i₂ ∧ j₁ < j₂
```

`Fin.mkDivMod_le_mkDivMod_iff` (theorem, [line 453](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean#L453))

```lean
theorem mkDivMod_le_mkDivMod_iff {i₁ i₂ : Fin m} {j₁ j₂ : Fin n} :
    mkDivMod i₁ j₁ ≤ mkDivMod i₂ j₂ ↔ i₁ < i₂ ∨ i₁ = i₂ ∧ j₁ ≤ j₂
```

## Depends on

- [Fin/Basic](basic.md)

## Sources

- [Batteries/Data/Fin/Lemmas.lean at 647da92a](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Fin/Lemmas.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Fin.Lemmas.json)
