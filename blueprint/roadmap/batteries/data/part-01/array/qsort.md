---
catalog: module
lean: Array.qsort_perm, Array.size_qsort, Array.mem_qsort, Array.getElem_qsort_of_lt_or_gt, Array.qsort_sorted, Array.pairwise_qsort
statement: formalized
proof: formalized
---

# Correctness of `Array.qsort`

`Batteries.Data.Array.QSort`, in [Batteries/Data/Array/QSort.lean](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean), by Mario Carneiro, François G. Dorais.

> We prove that `Array.qsort lt lo hi` permutes its input, leaves the array unchanged outside the
> range `lo..=hi`, and sorts that range whenever `lt` is asymmetric and `¬lt` is transitive.

`Array.qsort_perm` (theorem, [line 208](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean#L208))

```lean
public theorem qsort_perm {xs : Array α} {lt : α → α → Bool} {lo hi : Nat} :
    (xs.qsort lt lo hi).Perm xs
```

`Array.size_qsort` (theorem, [line 215](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean#L215))

```lean
public theorem size_qsort {xs : Array α} {lt : α → α → Bool} {lo hi : Nat} :
    (xs.qsort lt lo hi).size = xs.size
```

`Array.mem_qsort` (theorem, [line 219](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean#L219))

```lean
public theorem mem_qsort {xs : Array α} {lt : α → α → Bool} {lo hi : Nat} {a : α} :
    a ∈ xs.qsort lt lo hi ↔ a ∈ xs
```

`Array.getElem_qsort_of_lt_or_gt` (theorem, [line 224](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean#L224))

> `Array.qsort lt lo hi` does not change the array outside the range `lo..=hi`.

```lean
public theorem getElem_qsort_of_lt_or_gt {xs : Array α} {lt : α → α → Bool} {lo hi k : Nat}
    (hk : k < (xs.qsort lt lo hi).size) (h : k < lo ∨ hi < k) :
    (xs.qsort lt lo hi)[k] = xs[k]'(by simpa using hk)
```

`Array.qsort_sorted` (theorem, [line 244](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean#L244))

> `Array.qsort lt lo hi` sorts the range `lo..=hi` of the array, as long as `lt` is asymmetric
> and its negation is transitive (`¬lt a b → ¬lt b c → ¬lt a c`).

```lean
public theorem qsort_sorted {xs : Array α} {lt : α → α → Bool} {lo hi : Nat}
    (asymm : ∀ a b, lt a b → ¬lt b a) (trans : ∀ a b c, ¬lt a b → ¬lt b c → ¬lt a c)
    {i j : Nat} (hlo : lo ≤ i) (hij : i < j) (hj : j ≤ hi)
    (hj' : j < (xs.qsort lt lo hi).size) :
    ¬lt (xs.qsort lt lo hi)[j] (xs.qsort lt lo hi)[i]
```

`Array.pairwise_qsort` (theorem, [line 260](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean#L260))

> The result of `Array.qsort` is sorted, as long as `lt` is asymmetric and its negation is
> transitive (`¬lt a b → ¬lt b c → ¬lt a c`).

```lean
public theorem pairwise_qsort {xs : Array α} {lt : α → α → Bool}
    (asymm : ∀ a b, lt a b → ¬lt b a) (trans : ∀ a b c, ¬lt a b → ¬lt b c → ¬lt a c) :
    (xs.qsort lt).toList.Pairwise (fun a b => ¬lt b a)
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Array/QSort.lean at 647da92a](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Array/QSort.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Array.QSort.json)
