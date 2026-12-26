---
catalog: module
lean: Array.equalSet_eq_true, Array.idxOf?_toList, Array.toList_erase, Array.size_eraseIdxIfInBounds, Array.toList_drop, Array.back_push, Array.extract_empty_of_start_eq_stop, Array.extract_append_of_stop_le_size_left, Array.extract_append_of_size_left_le_start, Array.extract_eq_of_size_le_stop, Array.toList_swapIfInBounds
statement: formalized
proof: formalized
---

# Lemmas about `Array`

`Batteries.Data.Array.Lemmas`, in [Batteries/Data/Array/Lemmas.lean](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean), by Mario Carneiro, Gabriel Ebner.

> ## equalSet

`Array.equalSet_eq_true` (theorem, [line 23](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L23))

```lean
theorem equalSet_eq_true [BEq α] [LawfulBEq α] (xs ys : Array α) :
    xs.equalSet ys = true ↔ ∀ a, a ∈ xs ↔ a ∈ ys
```

> ## idxOf?

`Array.idxOf?_toList` (theorem, [line 31](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L31))

```lean
theorem idxOf?_toList [BEq α] {a : α} {l : Array α} :
    l.toList.idxOf? a = l.idxOf? a
```

> ## erase

`Array.toList_erase` (theorem, [line 38](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L38))

```lean
theorem toList_erase [BEq α] (l : Array α) (a : α) :
    (l.erase a).toList = l.toList.erase a
```

`Array.size_eraseIdxIfInBounds` (theorem, [line 43](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L43))

```lean
theorem size_eraseIdxIfInBounds (a : Array α) (i : Nat) :
    (a.eraseIdxIfInBounds i).size = if i < a.size then a.size-1 else a.size
```

`Array.toList_drop` (theorem, [line 47](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L47))

```lean
theorem toList_drop (as: Array α) (n : Nat) :
    (as.drop n).toList = as.toList.drop n
```

> ## back

`Array.back_push` (theorem, [line 53](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L53))

```lean
theorem back_push {xs : Array α} {x : α} : (xs.push x).back = x
```

> ## set

> ## map

> ## mem

> ## insertAt

> ## extract

`Array.extract_empty_of_start_eq_stop` (theorem, [line 66](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L66))

```lean
theorem extract_empty_of_start_eq_stop {a : Array α} :
    a.extract i i = #[]
```

`Array.extract_append_of_stop_le_size_left` (theorem, [line 69](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L69))

```lean
theorem extract_append_of_stop_le_size_left {a b : Array α} (h : j ≤ a.size) :
    (a ++ b).extract i j = a.extract i j
```

`Array.extract_append_of_size_left_le_start` (theorem, [line 72](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L72))

```lean
theorem extract_append_of_size_left_le_start {a b : Array α} (h : a.size ≤ i) :
    (a ++ b).extract i j = b.extract (i - a.size) (j - a.size)
```

`Array.extract_eq_of_size_le_stop` (theorem, [line 76](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L76))

```lean
theorem extract_eq_of_size_le_stop {a : Array α} (h : a.size ≤ j) :
    a.extract i j = a.extract i
```

> ## swapIfInBounds

`Array.toList_swapIfInBounds` (theorem, [line 80](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean#L80))

```lean
theorem toList_swapIfInBounds {a : Array α} :
    (a.swapIfInBounds i j).toList = a.toList.swap i j
```

## Depends on

- [Definitions on Arrays](basic.md)
- [Definitions on `List`](../list/part-01/basic.md)

## Proof depends on

- [Lemmas about `List`](../list/part-01/lemmas.md)

## Sources

- [Batteries/Data/Array/Lemmas.lean at 5da06888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Array/Lemmas.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Array.Lemmas.json)
