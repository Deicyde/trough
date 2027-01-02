---
catalog: module
lean: Batteries.BinaryHeap.popMax_perm, Batteries.BinaryHeap.toSortedArray_perm, Batteries.BinaryHeap.size_empty, Batteries.BinaryHeap.size_singleton, Batteries.BinaryHeap.empty_wf, Batteries.BinaryHeap.singleton_wf, Batteries.BinaryHeap.max_empty, Batteries.BinaryHeap.max_singleton, Batteries.BinaryHeap.mkHeap_wf, Batteries.BinaryHeap.mkHeap_perm, Batteries.BinaryHeap.extractMax_fst, Batteries.BinaryHeap.extractMax_snd, Batteries.BinaryHeap.size_decreaseKey, Batteries.BinaryHeap.size_increaseKey, Batteries.BinaryHeap.insert_wf, Batteries.BinaryHeap.mem_empty, Batteries.BinaryHeap.mem_singleton, Batteries.BinaryHeap.mem_insert, Batteries.BinaryHeap.mem_iff_get, Batteries.BinaryHeap.max_ge_all, Batteries.BinaryHeap.popMax_wf, Batteries.BinaryHeap.replaceMax_wf, Batteries.BinaryHeap.insertExtractMax_wf, Batteries.BinaryHeap.size_insertExtractMax, Batteries.BinaryHeap.insertExtractMax_fst_of_empty, Batteries.BinaryHeap.insertExtractMax_fst_of_lt, Batteries.BinaryHeap.insertExtractMax_fst_of_not_lt, Batteries.BinaryHeap.insertExtractMax_empty, Batteries.BinaryHeap.replaceMax_empty, Batteries.BinaryHeap.size_replaceMax_of_empty, Batteries.BinaryHeap.size_replaceMax_of_nonempty, Batteries.BinaryHeap.replaceMax_fst, Batteries.BinaryHeap.popMax_empty, Batteries.BinaryHeap.extractMax_empty, Batteries.BinaryHeap.mem_of_mem_popMax, Batteries.BinaryHeap.decreaseKey_wf, Batteries.BinaryHeap.increaseKey_wf, Batteries.BinaryHeap.toSortedArray_sorted, Batteries.BinaryHeap.size_toSortedArray, Batteries.BinaryHeap.mem_toSortedArray, Array.toBinaryHeap_wf, Vector.toBinaryHeap_wf, Array.size_toBinaryHeap, Batteries.Vector.size_toBinaryHeap, Array.mem_toBinaryHeap, Batteries.Vector.mem_toBinaryHeap, Array.heapSort_perm, Array.size_heapSort, Array.heapSort_sorted
statement: formalized
proof: formalized
---

# Lemmas about `BinaryHeap`

`Batteries.Data.BinaryHeap.Lemmas`, in [Batteries/Data/BinaryHeap/Lemmas.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean), by Chad Sharp.

> ## heapifyDown related lemmas

> ## heapifyUp related lemmas

> Other permutation related lemmas

`Batteries.BinaryHeap.popMax_perm` (theorem, [line 269](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L269))

> popMax returns a permutation: the original is a perm of max :: popMax

```lean
public theorem popMax_perm [Ord α] {heap : BinaryHeap α} (h : 0 < heap.size) :
    (heap.arr[0] :: heap.popMax.arr.toList).Perm heap.arr.toList
```

`Batteries.BinaryHeap.toSortedArray_perm` (theorem, [line 306](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L306))

> `toSortedArray` produces a permutation of the heap.

```lean
public theorem toSortedArray_perm [Ord α] (heap : BinaryHeap α) :
    heap.toSortedArray.Perm heap.arr
```

`Batteries.BinaryHeap.size_empty` (theorem, [line 339](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L339))

```lean
theorem size_empty [Ord α] : (@empty α).size = 0
```

`Batteries.BinaryHeap.size_singleton` (theorem, [line 343](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L343))

```lean
theorem size_singleton [Ord α] {x : α} : (singleton x).size = 1
```

`Batteries.BinaryHeap.empty_wf` (theorem, [line 347](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L347))

```lean
theorem empty_wf [Ord α] : WF (empty : BinaryHeap α)
```

`Batteries.BinaryHeap.singleton_wf` (theorem, [line 352](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L352))

```lean
theorem singleton_wf [Ord α] {x : α} : WF (singleton x)
```

`Batteries.BinaryHeap.max_empty` (theorem, [line 357](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L357))

```lean
theorem max_empty [Ord α] : (empty : BinaryHeap α).max = none
```

`Batteries.BinaryHeap.max_singleton` (theorem, [line 361](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L361))

```lean
theorem max_singleton [Ord α] {x : α} : (singleton x).max = some x
```

`Batteries.BinaryHeap.mkHeap_wf` (theorem, [line 366](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L366))

> Constructing a heap from a vector produces a well-formed heap.

```lean
theorem mkHeap_wf [Ord α] [Std.TransOrd α] {a : Vector α sz} :
    WF.TopDown (mkHeap a)
```

`Batteries.BinaryHeap.mkHeap_perm` (theorem, [line 371](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L371))

```lean
theorem mkHeap_perm [Ord α] {a : Vector α sz} : (mkHeap a).toArray.Perm a.toArray
```

`Batteries.BinaryHeap.extractMax_fst` (theorem, [line 375](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L375))

```lean
theorem extractMax_fst [Ord α] (heap : BinaryHeap α) :
    heap.extractMax.1 = heap.max
```

`Batteries.BinaryHeap.extractMax_snd` (theorem, [line 379](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L379))

```lean
theorem extractMax_snd [Ord α] (heap : BinaryHeap α) :
    heap.extractMax.2 = heap.popMax
```

`Batteries.BinaryHeap.size_decreaseKey` (theorem, [line 383](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L383))

```lean
theorem size_decreaseKey [Ord α] (heap : BinaryHeap α) (i : Fin heap.size) (x : α) :
    (heap.decreaseKey i x).size = heap.size
```

`Batteries.BinaryHeap.size_increaseKey` (theorem, [line 388](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L388))

```lean
theorem size_increaseKey [Ord α] (heap : BinaryHeap α) (i : Fin heap.size) (x : α) :
    (heap.increaseKey i x).size = heap.size
```

`Batteries.BinaryHeap.insert_wf` (theorem, [line 393](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L393))

```lean
theorem insert_wf [Ord α] [Std.TransOrd α] {heap : BinaryHeap α} (h_wf : heap.WF) :
    (heap.insert x).WF
```

`Batteries.BinaryHeap.mem_empty` (theorem, [line 403](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L403))

```lean
theorem mem_empty [Ord α] {x : α} : ¬x ∈ empty
```

`Batteries.BinaryHeap.mem_singleton` (theorem, [line 407](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L407))

```lean
theorem mem_singleton [Ord α] {x : α} : x ∈ singleton y ↔ x = y
```

`Batteries.BinaryHeap.mem_insert` (theorem, [line 411](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L411))

```lean
theorem mem_insert [Ord α] {heap : BinaryHeap α} :
    y ∈ heap.insert x ↔ y ∈ heap ∨ y = x
```

`Batteries.BinaryHeap.mem_iff_get` (theorem, [line 415](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L415))

```lean
theorem mem_iff_get [Ord α] {heap : BinaryHeap α} :
    a ∈ heap ↔ ∃ i : Fin heap.size, heap.get i = a
```

`Batteries.BinaryHeap.max_ge_all` (theorem, [line 421](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L421))

```lean
theorem max_ge_all [Ord α] [Std.TransOrd α]
    {heap : BinaryHeap α} (hwf : WF heap) (h_in: y ∈ heap) (h_ne : heap.size > 0) :
    compare (heap.max.get <| by simp_all [max,size]) y |>.isGE
```

`Batteries.BinaryHeap.popMax_wf` (theorem, [line 431](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L431))

> Removing the maximum element from a well-formed heap preserves well-formedness.

```lean
theorem popMax_wf [Ord α] [Std.TransOrd α] {heap : BinaryHeap α} (h_wf : WF heap) :
    WF (heap.popMax)
```

`Batteries.BinaryHeap.replaceMax_wf` (theorem, [line 442](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L442))

> Replacing the maximum element in a well-formed heap preserves well-formedness.

```lean
theorem replaceMax_wf [Ord α] [Std.TransOrd α] {heap : BinaryHeap α} (h_wf : WF heap) :
    WF (heap.replaceMax x).2
```

`Batteries.BinaryHeap.insertExtractMax_wf` (theorem, [line 450](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L450))

```lean
theorem insertExtractMax_wf [Ord α] [Std.TransOrd α] {heap : BinaryHeap α} (h_wf : WF heap) :
    WF (heap.insertExtractMax x).2
```

`Batteries.BinaryHeap.size_insertExtractMax` (theorem, [line 460](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L460))

```lean
theorem size_insertExtractMax [Ord α] (heap : BinaryHeap α) (x : α) :
    (heap.insertExtractMax x).2.size = heap.size
```

`Batteries.BinaryHeap.insertExtractMax_fst_of_empty` (theorem, [line 465](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L465))

```lean
theorem insertExtractMax_fst_of_empty [Ord α] {heap : BinaryHeap α} (h : heap.size = 0) (x : α) :
    (heap.insertExtractMax x).1 = x
```

`Batteries.BinaryHeap.insertExtractMax_fst_of_lt` (theorem, [line 469](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L469))

```lean
theorem insertExtractMax_fst_of_lt [Ord α] {heap : BinaryHeap α}
    (hmax : heap.max = some m) (h_lt : (compare x m).isLT) :
    (heap.insertExtractMax x).1 = m
```

`Batteries.BinaryHeap.insertExtractMax_fst_of_not_lt` (theorem, [line 474](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L474))

```lean
theorem insertExtractMax_fst_of_not_lt [Ord α] {heap : BinaryHeap α}
    (hmax : heap.max = some m) (h_nlt : ¬(compare x m).isLT) :
    (heap.insertExtractMax x).1 = x
```

`Batteries.BinaryHeap.insertExtractMax_empty` (theorem, [line 480](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L480))

```lean
theorem insertExtractMax_empty [Ord α] (x : α) : empty.insertExtractMax x = (x, empty)
```

`Batteries.BinaryHeap.replaceMax_empty` (theorem, [line 484](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L484))

```lean
theorem replaceMax_empty [Ord α] (x : α) : empty.replaceMax x = (none, singleton x)
```

`Batteries.BinaryHeap.size_replaceMax_of_empty` (theorem, [line 488](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L488))

```lean
theorem size_replaceMax_of_empty [Ord α] {heap : BinaryHeap α} (h : heap.size = 0) (x : α) :
    (heap.replaceMax x).2.size = 1
```

`Batteries.BinaryHeap.size_replaceMax_of_nonempty` (theorem, [line 493](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L493))

```lean
theorem size_replaceMax_of_nonempty [Ord α] {heap : BinaryHeap α} (h : heap.size ≠ 0) (x : α) :
    (heap.replaceMax x).2.size = heap.size
```

`Batteries.BinaryHeap.replaceMax_fst` (theorem, [line 499](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L499))

```lean
theorem replaceMax_fst [Ord α] (heap : BinaryHeap α) (x : α) :
    (heap.replaceMax x).1 = heap.max
```

`Batteries.BinaryHeap.popMax_empty` (theorem, [line 504](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L504))

```lean
theorem popMax_empty [Ord α] : (empty : BinaryHeap α).popMax = empty
```

`Batteries.BinaryHeap.extractMax_empty` (theorem, [line 508](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L508))

```lean
theorem extractMax_empty [Ord α] : (empty : BinaryHeap α).extractMax = (none, empty)
```

`Batteries.BinaryHeap.mem_of_mem_popMax` (theorem, [line 512](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L512))

> Elements in popMax were in the original heap

```lean
theorem mem_of_mem_popMax [Ord α] {heap : BinaryHeap α} (h : x ∈ heap.popMax) :
    x ∈ heap
```

`Batteries.BinaryHeap.decreaseKey_wf` (theorem, [line 522](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L522))

> Decreasing a key value in a well-formed heap and reheapifying downward preserves
> well-formedness.

```lean
theorem decreaseKey_wf [Ord α] [Std.TransOrd α] {heap : BinaryHeap α}
    {i : Fin heap.size} (hwf : WF heap) (h_ge : compare (heap.get i) x |>.isGE) :
    WF (heap.decreaseKey i x)
```

`Batteries.BinaryHeap.increaseKey_wf` (theorem, [line 538](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L538))

> Increasing a key value in a well-formed heap and reheapifying upward preserves well-formedness.

```lean
theorem increaseKey_wf [Ord α] [Std.TransOrd α] {heap : BinaryHeap α}
    {i : Fin heap.size} (h_wf : WF heap) (h_ge : compare x (heap.get i) |>.isGE) :
    WF (heap.increaseKey i x)
```

`Batteries.BinaryHeap.toSortedArray_sorted` (theorem, [line 565](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L565))

> toSortedArray produces a sorted array if the heap is well-formed

```lean
theorem toSortedArray_sorted [Ord α] [Std.TransOrd α] {heap : BinaryHeap α} (hwf : WF heap) :
    heap.toSortedArray.toList.Pairwise (compare · · |>.isGE)
```

`Batteries.BinaryHeap.size_toSortedArray` (theorem, [line 570](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L570))

```lean
theorem size_toSortedArray [Ord α] {heap : BinaryHeap α} : heap.toSortedArray.size = heap.size
```

`Batteries.BinaryHeap.mem_toSortedArray` (theorem, [line 574](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L574))

```lean
theorem mem_toSortedArray [Ord α] {heap : BinaryHeap α} {x : α} :
    x ∈ heap.toSortedArray ↔ x ∈ heap
```

`Array.toBinaryHeap_wf` (theorem, [line 586](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L586))

> Converting an array to a binary heap produces a well-formed heap.

```lean
theorem Array.toBinaryHeap_wf [Ord α] [Std.TransOrd α] {a : Array α} : WF (a.toBinaryHeap)
```

`Vector.toBinaryHeap_wf` (theorem, [line 591](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L591))

> Converting a vector to a binary heap produces a well-formed heap.

```lean
theorem Vector.toBinaryHeap_wf [Ord α] [Std.TransOrd α] {a : Vector α sz} :
    WF a.toBinaryHeap
```

`Array.size_toBinaryHeap` (theorem, [line 596](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L596))

```lean
theorem Array.size_toBinaryHeap [Ord α] {a : Array α} : a.toBinaryHeap.size = a.size
```

`Batteries.Vector.size_toBinaryHeap` (theorem, [line 600](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L600))

```lean
theorem Batteries.Vector.size_toBinaryHeap [Ord α] {a : Vector α sz} :
    a.toBinaryHeap.size = sz
```

`Array.mem_toBinaryHeap` (theorem, [line 605](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L605))

```lean
theorem Array.mem_toBinaryHeap [Ord α] {a : Array α} : x ∈ a.toBinaryHeap ↔ x ∈ a
```

`Batteries.Vector.mem_toBinaryHeap` (theorem, [line 609](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L609))

```lean
theorem Batteries.Vector.mem_toBinaryHeap [Ord α] {a : Vector α sz} {x : α} :
    x ∈ a.toBinaryHeap ↔ x ∈ a
```

`Array.heapSort_perm` (theorem, [line 614](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L614))

```lean
theorem Array.heapSort_perm [instOrd : Ord α] {a : Array α} : a.heapSort.Perm a
```

`Array.size_heapSort` (theorem, [line 620](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L620))

```lean
theorem Array.size_heapSort [Ord α] {a : Array α} : a.heapSort.size = a.size
```

`Array.heapSort_sorted` (theorem, [line 624](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean#L624))

> `heapSort` produces a sorted array.

```lean
theorem Array.heapSort_sorted [instOrd : Ord α] [Std.TransOrd α] {a : Array α} :
    a.heapSort.toList.Pairwise (compare · · |>.isLE)
```

## Depends on

- [WF](wf.md)

## Proof depends on

- [Lemmas about `Vector`](../../part-02/vector/lemmas.md)

## Sources

- [Batteries/Data/BinaryHeap/Lemmas.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/BinaryHeap/Lemmas.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.BinaryHeap.Lemmas.json)
