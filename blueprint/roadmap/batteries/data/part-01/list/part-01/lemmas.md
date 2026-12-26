---
catalog: module
lean: List.instNeZeroNatLengthCons, List.isEmpty_append, List.count_getElem_take_succ, List.count_getElem_take_lt_count, List.any_congr_mem, List.find?_zipIdx, List.next?_nil, List.next?_cons, List.infix_iff_exists_suffix_take, List.dropLast_eq_eraseIdx, List.set_eq_modify, List.set_eq_take_cons_drop, List.modify_eq_set_getElem?, List.modify_eq_set_get, List.getElem?_set_eq_of_lt, List.getElem?_set_of_lt, List.getElem?_set_of_lt', List.length_tail_add_one, List.extractP_eq_find?_eraseP, List.erase_eq_self_iff_forall_bne, List.removeAll_notin, List.removeAll_cons_notin, List.removeAll_cons_notin_rest, List.eraseDupsBy_sublist, List.eraseDups_sublist, List.nodup_eraseDups, List.replaceF_nil, List.replaceF_cons, List.replaceF_cons_of_some, List.replaceF_cons_of_none, List.replaceF_of_forall_none, List.exists_of_replaceF, List.exists_or_eq_self_of_replaceF, List.length_replaceF, List.disjoint_symm, List.disjoint_comm, List.disjoint_left, List.disjoint_right, List.disjoint_iff_ne, List.disjoint_of_subset_left, List.disjoint_of_subset_right, List.disjoint_of_disjoint_cons_left, List.disjoint_of_disjoint_cons_right, List.disjoint_nil_left, List.disjoint_nil_right, List.singleton_disjoint, List.disjoint_singleton, List.disjoint_append_left, List.disjoint_append_right, List.disjoint_cons_left, List.disjoint_cons_right, List.disjoint_of_disjoint_append_left_left, List.disjoint_of_disjoint_append_left_right, List.disjoint_of_disjoint_append_right_left, List.disjoint_of_disjoint_append_right_right, List.union_def, List.nil_union, List.cons_union, List.mem_union_iff, List.inter_def, List.mem_inter_iff, List.pair_mem_product, List.forIn_eq_bindList, List.mapM_eq_ok_iff_forall₂, List.exists_mapM_eq_ok_iff, List.mapM_eq_error_iff, List.mapM_eq_some_iff_forall₂, List.exists_mapM_eq_some_iff, List.isSome_mapM, List.mapM_eq_none_iff, List.allSome_eq_some_iff_forall₂, List.exists_allSome_eq_some_iff, List.isSome_allSome, List.allSome_eq_none_iff, List.diff_nil, List.diff_cons, List.diff_cons_right, List.diff_erase, List.nil_diff, List.cons_diff, List.cons_diff_of_mem, List.cons_diff_of_not_mem, List.diff_eq_foldl, List.diff_append, List.diff_sublist, List.diff_subset, List.mem_diff_of_mem, List.Sublist.diff_right, List.Sublist.erase_diff_erase_sublist, List.disjoint_take_drop, List.pairwise_cons_cons, List.Pairwise.isChain, List.rel_of_isChain_cons_cons, List.IsChain.rel, List.isChain_of_isChain_cons, List.IsChain.of_cons, List.isChain_cons_of_isChain_cons_cons, List.isChain_of_isChain_cons_cons, List.IsChain.imp, List.IsChain.cons_of_imp, List.IsChain.cons_of_imp_of_cons, List.IsChain.cons_of_imp_of_imp, List.isChain_iff_pairwise, List.IsChain.pairwise, List.isChain_iff_getElem, List.IsChain.getElem, List.isChain_range', List.isChain_lt_range', List.filterMap_range_getElem?, List.foldrIdx_nil, List.foldrIdx_cons, List.foldrIdx_start, List.foldrIdx_const, List.foldrIdx_eq_foldr_zipIdx, List.foldlIdx_nil, List.foldlIdx_cons, List.foldlIdx_start, List.foldlIdx_const, List.foldlIdx_eq_foldl_zipIdx, List.findIdxs_nil, List.findIdxs_cons, List.findIdxs_singleton, List.findIdxs_start, List.findIdxs_eq_filterMap_zipIdx, List.mem_findIdxs_iff_getElem_sub_pos, List.mem_findIdxs_iff_exists_getElem_pos, List.mem_findIdxs_iff_pos_getElem, List.ge_of_mem_findIdxs, List.lt_add_of_mem_findIdxs, List.findIdxs_eq_nil_iff, List.length_findIdxs, List.pairwise_findIdxs, List.isChain_findIdxs, List.nodup_findIdxs, List.findIdxs_map, List.findIdxs_append, List.findIdxs_take, List.le_getElem_findIdxs, List.getElem_findIdxs_lt, List.getElem_filter_eq_getElem_getElem_findIdxs_sub, List.getElem_filter_eq_getElem_getElem_findIdxs, List.getElem_getElem_findIdxs_sub, List.getElem_getElem_findIdxs, List.getElem_zero_findIdxs_eq_findIdx_add, List.getElem_zero_findIdxs_eq_findIdx, List.findIdx_add_mem_findIdxs, List.findIdx_mem_findIdxs, List.findIdxsValues_eq_zip_filter_findIdxs, List.unzip_findIdxsValues, List.findIdxNth_nil, List.findIdxNth_cons, List.findIdxNth_cons_zero, List.findIdxNth_cons_succ, List.findIdxNth_cons_of_neg, List.findIdxNth_cons_of_pos, List.findIdxNth_cons_zero_of_pos, List.findIdxNth_cons_succ_of_pos, List.getElem_findIdxs_eq_findIdxNth_add, List.getElem_findIdxs_eq_findIdxNth, List.pos_findIdxNth_getElem, List.findIdxNth_zero, List.findIdxNth_lt_length_iff, List.findIdxNth_eq_length_iff, List.findIdxNth_le_length, List.findIdxNth_lt_length_of_lt_countP, List.findIdxNth_eq_length_of_ge_countP, List.findIdxNth_le_findIdxNth_iff, List.findIdxNth_lt_findIdxNth_iff, List.findIdxNth_eq_findIdxNth_iff, List.findIdxNth_lt_findIdxNth_iff_of_lt_countP, List.findIdxNth_mono, List.findIdxNth_eq_findIdxNth_iff_of_left_lt_countP, List.findIdxNth_eq_findIdxNth_iff_of_right_lt_countP, List.findIdxNth_eq_findIdxNth_of_ge_countP_ge_countP, List.eraseIdx_idxOf_eq_erase, List.idxOf_eq_getD_idxOf?, List.idxsOf_nil, List.idxsOf_cons, List.idxsOf_start, List.idxsOf_eq_filterMap_zipIdx, List.mem_idxsOf_iff_getElem_sub_pos, List.mem_idxsOf_iff_exists_getElem_pos, List.mem_idxsOf_iff_getElem_pos, List.ge_of_mem_idxsOf, List.lt_add_of_mem_idxsOf, List.idxsOf_eq_nil_iff, List.length_idxsOf, List.pairwise_idxsOf, List.isChain_idxsOf, List.nodup_idxsOf, List.idxsOf_map, List.idxsOf_append, List.idxsOf_take, List.le_getElem_idxsOf, List.getElem_idxsOf_lt, List.getElem_getElem_idxsOf_sub, List.getElem_getElem_idxsOf_sub_of_lawful, List.getElem_getElem_idxsOf, List.getElem_getElem_idxsOf_of_lawful, List.mem_idxsOf_getElem, List.getElem_zero_idxsOf_eq_idxOf_add, List.getElem_zero_idxsOf_eq_idxOf, List.idxOf_add_mem_idxsOf, List.idxOf_mem_idxsOf, List.idxOfNth_nil, List.idxOfNth_cons, List.idxOfNth_cons_zero, List.idxOfNth_cons_succ, List.idxOfNth_cons_of_not_beq, List.idxOfNth_cons_of_beq, List.idxOfNth_cons_zero_of_beq, List.idxOfNth_cons_succ_of_beq, List.getElem_idxOf_eq_idxOfNth_add, List.getElem_idxOf_eq_idxOfNth, List.getElem_idxOfNth_beq, List.getElem_idxOfNth_eq, List.idxOfNth_zero, List.idxOfNth_lt_length_iff, List.idxOfNth_eq_length_iff, List.idxOfNth_le_length, List.idxOfNth_lt_length_of_lt_count, List.idxOfNth_eq_length_of_ge_count, List.idxOfNth_lt_idxOfNth_iff, List.idxOfNth_eq_idxOfNth_iff, List.idxOfNth_lt_idxOfNth_iff_of_lt_count, List.idxOfNth_mono, List.idxOfNth_eq_idxOfNth_iff_of_left_lt_count, List.idxOfNth_eq_idxOfNth_iff_of_right_lt_count, List.idxOfNth_eq_idxOfNth_of_ge_countP_ge_countP, List.countPBefore_nil, List.countPBefore_cons, List.countPBefore_cons_zero, List.countPBefore_cons_succ, List.countPBefore_zero, List.countPBefore_succ, List.countPBefore_cons_succ_of_neg, List.countPBefore_cons_succ_of_pos, List.countPBefore_eq_countP_take, List.countPBefore_of_ge_length, List.countPBefore_length, List.findIdxNth_countPBefore_of_lt_length_of_pos, List.countPBefore_findIdxNth_of_lt_countP, List.pos_iff_exists_findIdxNth, List.countPBefore_le_countP, List.countPBefore_mono, List.countPBefore_lt_countP_of_lt_length_of_pos, List.countBefore_nil, List.countBefore_cons, List.countBefore_zero, List.countBefore_cons_succ, List.countBefore_cons_succ_of_not_beq, List.countBefore_cons_succ_of_beq, List.countBefore_eq_count_take, List.countBefore_idxOfNth_of_lt_count, List.idxOfNth_countBefore_of_lt_length_of_beq, List.idxOfNth_countBefore_getElem, List.beq_iff_exists_findIdxNth, List.countBefore_le_count, List.countBefore_lt_count_of_lt_length_of_beq, List.countBefore_lt_count_getElem, List.countBefore_of_ge_length, List.insertP_loop, List.insertP_nil, List.insertP_cons_pos, List.insertP_cons_neg, List.length_insertP, List.mem_insertP, List.dropPrefix?_nil, List.dropPrefix?_eq_some_iff, List.dropPrefix?_append_of_beq, List.dropSuffix?_eq_some_iff, List.dropSuffix?_nil, List.dropInfix?_go_eq_some_iff, List.dropInfix?_eq_some_iff, List.dropInfix?_nil, List.isSome_isPrefixOf?_eq_isPrefixOf, List.isPrefixOf?_eq_some_iff_append_eq, List.append_eq_of_isPrefixOf?_eq_some, List.isSome_isSuffixOf?_eq_isSuffixOf, List.isSuffixOf?_eq_some_iff_append_eq, List.append_eq_of_isSuffixOf?_eq_some, List.get_finRange, List.finRange_eq_nil_iff, List.finRange_eq_pmap_range, List.map_get_finRange, List.map_getElem_finRange, List.map_coe_finRange_eq_range, List.prod_one_cons, List.prod_pair, List.prod_concat, List.prod_flatten, List.sum_zero_cons, List.sum_pair, List.sum_concat, List.sum_flatten, List.sum_take_add_sum_drop, List.prod_take_mul_prod_drop, List.take_succ_drop, List.max!_eq_max?_getD, List.max!_eq_max_of_ne_nil, List.max!_nil, List.min!_eq_min?_getD, List.min!_eq_min_of_ne_nil, List.min!_nil, List.swapAt_def, List.swap_nil, List.swap_cons, List.swap_cons_zero_left, List.swap_cons_zero_right, List.swap_eq, List.swap_eq_of_ge_left, List.swap_eq_of_ge_right, List.swap_eq_of_lt, List.swap_self, List.swap_comm, List.length_swap, List.getElem_swap_left, List.getElem_swap_right, List.getElem_swap_of_ne, List.getElem_swap_left_of_lt, List.getElem_swap_right_of_lt, List.getElem_swap, List.swap_swap, List.swap_swap_flip
statement: formalized
proof: formalized
---

# Lemmas about `List`

`Batteries.Data.List.Lemmas`, in [Batteries/Data/List/Lemmas.lean](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean), by Parikshit Khanna, Jeremy Avigad, Leonardo de Moura, Floris van Doorn, Mario Carneiro.

`List.instNeZeroNatLengthCons` (instance, [line 21](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L21))

```lean
instance instNeZeroNatLengthCons {a : α} {l : List α} : NeZero (a :: l).length
```

> ## isEmpty

`List.isEmpty_append` (theorem, [line 26](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L26))

```lean
theorem isEmpty_append {xs ys : List α} :
    (xs ++ ys).isEmpty = (xs.isEmpty && ys.isEmpty)
```

> ## count

`List.count_getElem_take_succ` (theorem, [line 32](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L32))

```lean
theorem count_getElem_take_succ [BEq α] [EquivBEq α] {xs : List α}
    {i : Nat} {hi} : (xs.take (i + 1)).count xs[i] = (xs.take i).count xs[i] + 1
```

`List.count_getElem_take_lt_count` (theorem, [line 36](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L36))

```lean
theorem count_getElem_take_lt_count [BEq α] [EquivBEq α] {xs : List α}
    {i : Nat} {hi} : (xs.take i).count (xs[i]'hi) < xs.count xs[i]
```

> ## any

`List.any_congr_mem` (theorem, [line 43](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L43))

```lean
theorem any_congr_mem {xs : List α} {p q : α → Bool} (h : ∀ a ∈ xs, p a = q a) :
    xs.any p = xs.any q
```

> ## zip

> ## zipIdx

`List.find?_zipIdx` (theorem, [line 55](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L55))

```lean
theorem find?_zipIdx {xs : List α} {p : α → Bool} {k : Nat} :
    (xs.zipIdx k).find? (fun ⟨x, _⟩ => p x) =
      (xs.findIdx? p).bind fun i => xs[i]?.map (·, i + k)
```

> ## next?

`List.next?_nil` (theorem, [line 68](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L68))

```lean
theorem next?_nil : @next? α [] = none
```

`List.next?_cons` (theorem, [line 69](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L69))

```lean
theorem next?_cons (a l) : @next? α (a :: l) = some (a, l)
```

> ## infix

`List.infix_iff_exists_suffix_take` (theorem, [line 73](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L73))

```lean
theorem infix_iff_exists_suffix_take {p l : List α} :
    p <:+: l ↔ ∃ j ≤ l.length, p <:+ l.take j
```

> ## dropLast

`List.dropLast_eq_eraseIdx` (theorem, [line 83](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L83))

```lean
theorem dropLast_eq_eraseIdx {xs : List α} {i : Nat} (last_idx : i + 1 = xs.length) :
    xs.dropLast = List.eraseIdx xs i
```

> ## set

`List.set_eq_modify` (theorem, [line 90](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L90))

```lean
theorem set_eq_modify (a : α) : ∀ n (l : List α), l.set n a = l.modify n (fun _ => a)
```

`List.set_eq_take_cons_drop` (theorem, [line 95](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L95))

```lean
theorem set_eq_take_cons_drop (a : α) {n l} (h : n < length l) :
    set l n a = take n l ++ a :: drop (n + 1) l
```

`List.modify_eq_set_getElem?` (theorem, [line 99](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L99))

```lean
theorem modify_eq_set_getElem? (f : α → α) :
    ∀ n (l : List α), l.modify n f = ((fun a => l.set n (f a)) <$> l[n]?).getD l
```

`List.modify_eq_set_get` (theorem, [line 106](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L106))

```lean
theorem modify_eq_set_get (f : α → α) {n} {l : List α} (h) :
    l.modify n f = l.set n (f (l.get ⟨n, h⟩))
```

`List.getElem?_set_eq_of_lt` (theorem, [line 110](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L110))

```lean
theorem getElem?_set_eq_of_lt (a : α) {n} {l : List α} (h : n < length l) :
    (set l n a)[n]? = some a
```

`List.getElem?_set_of_lt` (theorem, [line 113](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L113))

```lean
theorem getElem?_set_of_lt (a : α) {m n} (l : List α) (h : n < length l) :
    (set l m a)[n]? = if m = n then some a else l[n]?
```

`List.getElem?_set_of_lt'` (theorem, [line 117](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L117))

```lean
theorem getElem?_set_of_lt' (a : α) {m n} (l : List α) (h : m < length l) :
    (set l m a)[n]? = if m = n then some a else l[n]?
```

> ## tail

`List.length_tail_add_one` (theorem, [line 123](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L123))

```lean
theorem length_tail_add_one (l : List α) (h : 0 < length l) :
    (length (tail l)) + 1 = length l
```

> ## eraseP

`List.extractP_eq_find?_eraseP` (theorem, [line 128](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L128))

```lean
theorem extractP_eq_find?_eraseP
    (l : List α) : extractP p l = (find? p l, eraseP p l)
```

> ## erase

`List.erase_eq_self_iff_forall_bne` (theorem, [line 137](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L137))

```lean
theorem erase_eq_self_iff_forall_bne [BEq α] (a : α) (xs : List α) :
    xs.erase a = xs ↔ ∀ (x : α), x ∈ xs → ¬x == a
```

> ## removeAll

`List.removeAll_notin` (theorem, [line 143](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L143))

```lean
theorem removeAll_notin {α} [DecidableEq α] (xs ys : List α) {y : α} (hy : y ∈ ys) :
   y ∉ List.removeAll xs ys
```

`List.removeAll_cons_notin` (theorem, [line 149](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L149))

```lean
theorem removeAll_cons_notin {α} [DecidableEq α] (xs ys : List α) (y : α) :
   y ∉ List.removeAll xs (y :: ys)
```

`List.removeAll_cons_notin_rest` (theorem, [line 157](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L157))

```lean
theorem removeAll_cons_notin_rest {α} [DecidableEq α] (xs ys : List α) (y : α) :
  ∀ y' ∈ ys, y' ∉ List.removeAll xs (y :: ys)
```

> ## eraseDupsBy, eraseDups

`List.eraseDupsBy_sublist` (theorem, [line 165](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L165))

```lean
theorem eraseDupsBy_sublist {r : α → α → Bool} : ∀ {l : List α}, l.eraseDupsBy r <+ l
```

`List.eraseDups_sublist` (theorem, [line 173](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L173))

```lean
theorem eraseDups_sublist [BEq α] {l : List α} : l.eraseDups <+ l
```

`List.nodup_eraseDups` (theorem, [line 176](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L176))

```lean
theorem nodup_eraseDups [BEq α] [LawfulBEq α] : ∀ {l : List α}, l.eraseDups.Nodup
```

> ## replaceF

`List.replaceF_nil` (theorem, [line 187](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L187))

```lean
theorem replaceF_nil : [].replaceF p = []
```

`List.replaceF_cons` (theorem, [line 189](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L189))

```lean
theorem replaceF_cons (a : α) (l : List α) :
    (a :: l).replaceF p = match p a with
      | none => a :: replaceF p l
      | some a' => a' :: l
```

`List.replaceF_cons_of_some` (theorem, [line 194](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L194))

```lean
theorem replaceF_cons_of_some {l : List α} (p) (h : p a = some a') :
    (a :: l).replaceF p = a' :: l
```

`List.replaceF_cons_of_none` (theorem, [line 198](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L198))

```lean
theorem replaceF_cons_of_none {l : List α} (p) (h : p a = none) :
    (a :: l).replaceF p = a :: l.replaceF p
```

`List.replaceF_of_forall_none` (theorem, [line 201](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L201))

```lean
theorem replaceF_of_forall_none {l : List α} (h : ∀ a, a ∈ l → p a = none) : l.replaceF p = l
```

`List.exists_of_replaceF` (theorem, [line 206](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L206))

```lean
theorem exists_of_replaceF : ∀ {l : List α} {a a'} (_ : a ∈ l) (_ : p a = some a'),
    ∃ a a' l₁ l₂,
      (∀ b ∈ l₁, p b = none) ∧ p a = some a' ∧ l = l₁ ++ a :: l₂ ∧ l.replaceF p = l₁ ++ a' :: l₂
```

`List.exists_or_eq_self_of_replaceF` (theorem, [line 220](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L220))

```lean
theorem exists_or_eq_self_of_replaceF (p) (l : List α) :
    l.replaceF p = l ∨ ∃ a a' l₁ l₂,
      (∀ b ∈ l₁, p b = none) ∧ p a = some a' ∧ l = l₁ ++ a :: l₂ ∧ l.replaceF p = l₁ ++ a' :: l₂
```

`List.length_replaceF` (theorem, [line 230](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L230))

```lean
theorem length_replaceF : length (replaceF f l) = length l
```

> ## disjoint

`List.disjoint_symm` (theorem, [line 235](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L235))

```lean
theorem disjoint_symm (d : Disjoint l₁ l₂) : Disjoint l₂ l₁
```

`List.disjoint_comm` (theorem, [line 237](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L237))

```lean
theorem disjoint_comm : Disjoint l₁ l₂ ↔ Disjoint l₂ l₁
```

`List.disjoint_left` (theorem, [line 239](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L239))

```lean
theorem disjoint_left : Disjoint l₁ l₂ ↔ ∀ ⦃a⦄, a ∈ l₁ → a ∉ l₂
```

`List.disjoint_right` (theorem, [line 241](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L241))

```lean
theorem disjoint_right : Disjoint l₁ l₂ ↔ ∀ ⦃a⦄, a ∈ l₂ → a ∉ l₁
```

`List.disjoint_iff_ne` (theorem, [line 243](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L243))

```lean
theorem disjoint_iff_ne : Disjoint l₁ l₂ ↔ ∀ a ∈ l₁, ∀ b ∈ l₂, a ≠ b
```

`List.disjoint_of_subset_left` (theorem, [line 246](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L246))

```lean
theorem disjoint_of_subset_left (ss : l₁ ⊆ l) (d : Disjoint l l₂) : Disjoint l₁ l₂
```

`List.disjoint_of_subset_right` (theorem, [line 249](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L249))

```lean
theorem disjoint_of_subset_right (ss : l₂ ⊆ l) (d : Disjoint l₁ l) : Disjoint l₁ l₂
```

`List.disjoint_of_disjoint_cons_left` (theorem, [line 252](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L252))

```lean
theorem disjoint_of_disjoint_cons_left {l₁ l₂} : Disjoint (a :: l₁) l₂ → Disjoint l₁ l₂
```

`List.disjoint_of_disjoint_cons_right` (theorem, [line 255](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L255))

```lean
theorem disjoint_of_disjoint_cons_right {l₁ l₂} : Disjoint l₁ (a :: l₂) → Disjoint l₁ l₂
```

`List.disjoint_nil_left` (theorem, [line 258](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L258))

```lean
theorem disjoint_nil_left (l : List α) : Disjoint [] l
```

`List.disjoint_nil_right` (theorem, [line 260](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L260))

```lean
theorem disjoint_nil_right (l : List α) : Disjoint l []
```

`List.singleton_disjoint` (theorem, [line 263](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L263))

```lean
theorem singleton_disjoint : Disjoint [a] l ↔ a ∉ l
```

`List.disjoint_singleton` (theorem, [line 265](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L265))

```lean
theorem disjoint_singleton : Disjoint l [a] ↔ a ∉ l
```

`List.disjoint_append_left` (theorem, [line 268](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L268))

```lean
theorem disjoint_append_left : Disjoint (l₁ ++ l₂) l ↔ Disjoint l₁ l ∧ Disjoint l₂ l
```

`List.disjoint_append_right` (theorem, [line 271](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L271))

```lean
theorem disjoint_append_right : Disjoint l (l₁ ++ l₂) ↔ Disjoint l l₁ ∧ Disjoint l l₂
```

`List.disjoint_cons_left` (theorem, [line 274](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L274))

```lean
theorem disjoint_cons_left : Disjoint (a::l₁) l₂ ↔ (a ∉ l₂) ∧ Disjoint l₁ l₂
```

`List.disjoint_cons_right` (theorem, [line 277](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L277))

```lean
theorem disjoint_cons_right : Disjoint l₁ (a :: l₂) ↔ (a ∉ l₁) ∧ Disjoint l₁ l₂
```

`List.disjoint_of_disjoint_append_left_left` (theorem, [line 280](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L280))

```lean
theorem disjoint_of_disjoint_append_left_left (d : Disjoint (l₁ ++ l₂) l) : Disjoint l₁ l
```

`List.disjoint_of_disjoint_append_left_right` (theorem, [line 283](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L283))

```lean
theorem disjoint_of_disjoint_append_left_right (d : Disjoint (l₁ ++ l₂) l) : Disjoint l₂ l
```

`List.disjoint_of_disjoint_append_right_left` (theorem, [line 286](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L286))

```lean
theorem disjoint_of_disjoint_append_right_left (d : Disjoint l (l₁ ++ l₂)) : Disjoint l l₁
```

`List.disjoint_of_disjoint_append_right_right` (theorem, [line 289](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L289))

```lean
theorem disjoint_of_disjoint_append_right_right (d : Disjoint l (l₁ ++ l₂)) : Disjoint l l₂
```

> ## union

`List.union_def` (theorem, [line 298](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L298))

```lean
theorem union_def (l₁ l₂ : List α)  : l₁ ∪ l₂ = foldr .insert l₂ l₁
```

`List.nil_union` (theorem, [line 300](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L300))

```lean
theorem nil_union (l : List α) : nil ∪ l = l
```

`List.cons_union` (theorem, [line 302](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L302))

```lean
theorem cons_union (a : α) (l₁ l₂ : List α) :
    (a :: l₁) ∪ l₂ = (l₁ ∪ l₂).insert a
```

`List.mem_union_iff` (theorem, [line 305](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L305))

```lean
theorem mem_union_iff [LawfulBEq α] {x : α} {l₁ l₂ : List α} :
    x ∈ l₁ ∪ l₂ ↔ x ∈ l₁ ∨ x ∈ l₂
```

> ## inter

`List.inter_def` (theorem, [line 312](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L312))

```lean
theorem inter_def [BEq α] (l₁ l₂ : List α)  : l₁ ∩ l₂ = filter (elem · l₂) l₁
```

`List.mem_inter_iff` (theorem, [line 314](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L314))

```lean
theorem mem_inter_iff [BEq α] [LawfulBEq α] {x : α} {l₁ l₂ : List α} :
    x ∈ l₁ ∩ l₂ ↔ x ∈ l₁ ∧ x ∈ l₂
```

> ## product

`List.pair_mem_product` (theorem, [line 322](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L322))

> List.prod satisfies a specification of cartesian product on lists.

```lean
theorem pair_mem_product {xs : List α} {ys : List β} {x : α} {y : β} :
    (x, y) ∈ product xs ys ↔ x ∈ xs ∧ y ∈ ys
```

> ## monadic operations

`List.forIn_eq_bindList` (theorem, [line 329](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L329))

```lean
theorem forIn_eq_bindList [Monad m] [LawfulMonad m]
    (f : α → β → m (ForInStep β)) (l : List α) (init : β) :
    forIn l init f = ForInStep.run <$> (ForInStep.yield init).bindList f l
```

`List.mapM_eq_ok_iff_forall₂` (theorem, [line 335](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L335))

```lean
theorem mapM_eq_ok_iff_forall₂ {f : α → Except ε β} {l : List α} {bs : List β} :
    l.mapM f = .ok bs ↔ Forall₂ (fun a b => f a = .ok b) l bs
```

`List.exists_mapM_eq_ok_iff` (theorem, [line 339](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L339))

```lean
theorem exists_mapM_eq_ok_iff {f : α → Except ε β} {l : List α} :
    (∃ bs, l.mapM f = .ok bs) ↔ ∀ a ∈ l, ∃ b, f a = .ok b
```

`List.mapM_eq_error_iff` (theorem, [line 345](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L345))

> `mapM f` fails with `e` iff some element `a` fails with `e` and every element before it
> succeeds; `a` is the first failing element, since `mapM` stops at the first error.

```lean
theorem mapM_eq_error_iff {f : α → Except ε β} {l : List α} {e : ε} :
    l.mapM f = .error e ↔
      ∃ l₁ a l₂, l = l₁ ++ a :: l₂ ∧ (∀ x ∈ l₁, ∃ b, f x = .ok b) ∧ f a = .error e
```

`List.mapM_eq_some_iff_forall₂` (theorem, [line 356](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L356))

```lean
theorem mapM_eq_some_iff_forall₂ {f : α → Option β} {l : List α} {bs : List β} :
    l.mapM f = some bs ↔ Forall₂ (fun a b => f a = some b) l bs
```

`List.exists_mapM_eq_some_iff` (theorem, [line 360](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L360))

```lean
theorem exists_mapM_eq_some_iff {f : α → Option β} {l : List α} :
    (∃ bs, l.mapM f = some bs) ↔ ∀ a ∈ l, ∃ b, f a = some b
```

`List.isSome_mapM` (theorem, [line 364](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L364))

```lean
theorem isSome_mapM {f : α → Option β} {l : List α} :
    (l.mapM f).isSome ↔ ∀ a ∈ l, (f a).isSome
```

`List.mapM_eq_none_iff` (theorem, [line 368](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L368))

```lean
theorem mapM_eq_none_iff {f : α → Option β} {l : List α} :
    l.mapM f = none ↔ ∃ a ∈ l, f a = none
```

`List.allSome_eq_some_iff_forall₂` (theorem, [line 372](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L372))

```lean
theorem allSome_eq_some_iff_forall₂ {l : List (Option α)} {as : List α} :
    l.allSome = some as ↔ Forall₂ (fun o a => o = some a) l as
```

`List.exists_allSome_eq_some_iff` (theorem, [line 376](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L376))

```lean
theorem exists_allSome_eq_some_iff {l : List (Option α)} :
    (∃ as, l.allSome = some as) ↔ ∀ o ∈ l, ∃ a, o = some a
```

`List.isSome_allSome` (theorem, [line 380](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L380))

```lean
theorem isSome_allSome {l : List (Option α)} : l.allSome.isSome ↔ ∀ o ∈ l, o.isSome
```

`List.allSome_eq_none_iff` (theorem, [line 383](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L383))

```lean
theorem allSome_eq_none_iff {l : List (Option α)} : l.allSome = none ↔ none ∈ l
```

> ## diff

`List.diff_nil` (theorem, [line 391](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L391))

```lean
theorem diff_nil (l : List α) : l.diff [] = l
```

`List.diff_cons` (theorem, [line 395](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L395))

```lean
theorem diff_cons (l₁ l₂ : List α) (a : α) : l₁.diff (a :: l₂) = (l₁.erase a).diff l₂
```

`List.diff_cons_right` (theorem, [line 398](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L398))

```lean
theorem diff_cons_right (l₁ l₂ : List α) (a : α) : l₁.diff (a :: l₂) = (l₁.diff l₂).erase a
```

`List.diff_erase` (theorem, [line 401](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L401))

```lean
theorem diff_erase (l₁ l₂ : List α) (a : α) : (l₁.diff l₂).erase a = (l₁.erase a).diff l₂
```

`List.nil_diff` (theorem, [line 404](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L404))

```lean
theorem nil_diff (l : List α) : [].diff l = []
```

`List.cons_diff` (theorem, [line 407](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L407))

```lean
theorem cons_diff (a : α) (l₁ l₂ : List α) :
    (a :: l₁).diff l₂ = if a ∈ l₂ then l₁.diff (l₂.erase a) else a :: l₁.diff l₂
```

`List.cons_diff_of_mem` (theorem, [line 418](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L418))

```lean
theorem cons_diff_of_mem {a : α} {l₂ : List α} (h : a ∈ l₂) (l₁ : List α) :
    (a :: l₁).diff l₂ = l₁.diff (l₂.erase a)
```

`List.cons_diff_of_not_mem` (theorem, [line 421](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L421))

```lean
theorem cons_diff_of_not_mem {a : α} {l₂ : List α} (h : a ∉ l₂) (l₁ : List α) :
    (a :: l₁).diff l₂ = a :: l₁.diff l₂
```

`List.diff_eq_foldl` (theorem, [line 424](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L424))

```lean
theorem diff_eq_foldl : ∀ l₁ l₂ : List α, l₁.diff l₂ = foldl List.erase l₁ l₂
```

`List.diff_append` (theorem, [line 428](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L428))

```lean
theorem diff_append (l₁ l₂ l₃ : List α) : l₁.diff (l₂ ++ l₃) = (l₁.diff l₂).diff l₃
```

`List.diff_sublist` (theorem, [line 431](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L431))

```lean
theorem diff_sublist : ∀ l₁ l₂ : List α, l₁.diff l₂ <+ l₁
  | _, [] => .refl _
  | l₁, a :: l₂ =>
    calc
      l₁.diff (a :: l₂) = (l₁.erase a).diff l₂
```

`List.diff_subset` (theorem, [line 439](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L439))

```lean
theorem diff_subset (l₁ l₂ : List α) : l₁.diff l₂ ⊆ l₁
```

`List.mem_diff_of_mem` (theorem, [line 441](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L441))

```lean
theorem mem_diff_of_mem {a : α} : ∀ {l₁ l₂ : List α}, a ∈ l₁ → a ∉ l₂ → a ∈ l₁.diff l₂
```

`List.Sublist.diff_right` (theorem, [line 447](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L447))

```lean
theorem Sublist.diff_right : ∀ {l₁ l₂ l₃ : List α}, l₁ <+ l₂ → l₁.diff l₃ <+ l₂.diff l₃
```

`List.Sublist.erase_diff_erase_sublist` (theorem, [line 451](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L451))

```lean
theorem Sublist.erase_diff_erase_sublist {a : α} :
    ∀ {l₁ l₂ : List α}, l₁ <+ l₂ → (l₂.erase a).diff (l₁.erase a) <+ l₂.diff l₁
```

> ## drop

`List.disjoint_take_drop` (theorem, [line 465](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L465))

```lean
theorem disjoint_take_drop : ∀ {l : List α}, l.Nodup → m ≤ n → Disjoint (l.take m) (l.drop n)
```

> ## Pairwise

`List.pairwise_cons_cons` (theorem, [line 479](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L479))

```lean
theorem pairwise_cons_cons :
    Pairwise R (a :: b :: l) ↔ R a b ∧ Pairwise R (a :: l) ∧ Pairwise R (b :: l)
```

`List.Pairwise.isChain` (theorem, [line 483](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L483))

```lean
protected theorem Pairwise.isChain (p : Pairwise R l) : IsChain R l
```

> ## IsChain

`List.rel_of_isChain_cons_cons` (theorem, [line 488](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L488))

```lean
theorem rel_of_isChain_cons_cons (p : IsChain R (a :: b :: l)) : R a b
```

`List.IsChain.rel` (alias, [line 491](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L491))

```lean
alias IsChain.rel
```

`List.isChain_of_isChain_cons` (theorem, [line 493](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L493))

```lean
theorem isChain_of_isChain_cons (p : IsChain R (b :: l)) : IsChain R l
```

`List.IsChain.of_cons` (alias, [line 495](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L495))

```lean
alias IsChain.of_cons
```

`List.isChain_cons_of_isChain_cons_cons` (theorem, [line 498](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L498))

```lean
theorem isChain_cons_of_isChain_cons_cons : IsChain R (a :: b :: l) →
    IsChain R (b :: l)
```

`List.isChain_of_isChain_cons_cons` (theorem, [line 502](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L502))

```lean
theorem isChain_of_isChain_cons_cons : IsChain R (a :: b :: l) →
    IsChain R l
```

`List.IsChain.imp` (theorem, [line 506](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L506))

```lean
theorem IsChain.imp (H : ∀ ⦃a b : α⦄, R a b → S a b)
    (p : IsChain R l) : IsChain S l
```

`List.IsChain.cons_of_imp` (theorem, [line 509](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L509))

```lean
theorem IsChain.cons_of_imp (h : ∀ c, R a c → R b c) :
    IsChain R (a :: l) → IsChain R (b :: l)
```

`List.IsChain.cons_of_imp_of_cons` (alias, [line 513](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L513))

```lean
alias IsChain.cons_of_imp_of_cons
```

`List.IsChain.cons_of_imp_of_imp` (theorem, [line 515](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L515))

```lean
theorem IsChain.cons_of_imp_of_imp (HRS : ∀ ⦃a b : α⦄, R a b → S a b)
    (Hab : ∀ ⦃c⦄, R a c → S b c) (h : IsChain R (a :: l)) : IsChain S (b :: l)
```

`List.isChain_iff_pairwise` (theorem, [line 519](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L519))

```lean
theorem isChain_iff_pairwise [Trans R R R] : IsChain R l ↔ Pairwise R l
```

`List.IsChain.pairwise` (theorem, [line 525](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L525))

```lean
protected theorem IsChain.pairwise [Trans R R R] (c : IsChain R l) :
    Pairwise R l
```

`List.isChain_iff_getElem` (theorem, [line 528](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L528))

```lean
theorem isChain_iff_getElem {l : List α} :
    IsChain R l ↔ ∀ (i : Nat) (_hi : i + 1 < l.length), R l[i] l[i + 1]
```

`List.IsChain.getElem` (theorem, [line 533](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L533))

```lean
theorem IsChain.getElem {l : List α} (c : IsChain R l) (i : Nat) (hi : i + 1 < l.length) :
    R l[i] l[i + 1]
```

> ## range', range

`List.isChain_range'` (theorem, [line 538](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L538))

```lean
theorem isChain_range' (s : Nat) : ∀ n step : Nat,
    IsChain (fun a b => b = a + step) (range' s n step)
```

`List.isChain_lt_range'` (theorem, [line 544](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L544))

```lean
theorem isChain_lt_range' (s n : Nat) (h : 0 < step) :
    IsChain (· < ·) (range' s n step)
```

`List.filterMap_range_getElem?` (theorem, [line 548](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L548))

```lean
theorem filterMap_range_getElem? {xs : List α} :
    (range xs.length).filterMap (xs[·]?) = xs
```

> ## foldrIdx

`List.foldrIdx_nil` (theorem, [line 558](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L558))

```lean
theorem foldrIdx_nil : ([] : List α).foldrIdx f i s = i
```

`List.foldrIdx_cons` (theorem, [line 560](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L560))

```lean
theorem foldrIdx_cons :
    (x :: xs : List α).foldrIdx f i s = f s x (foldrIdx f i xs (s + 1))
```

`List.foldrIdx_start` (theorem, [line 563](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L563))

```lean
theorem foldrIdx_start :
    (xs : List α).foldrIdx f i s = (xs : List α).foldrIdx (f <| · + s) i
```

`List.foldrIdx_const` (theorem, [line 567](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L567))

```lean
theorem foldrIdx_const : (xs : List α).foldrIdx (Function.const Nat f) i s = xs.foldr f i
```

`List.foldrIdx_eq_foldr_zipIdx` (theorem, [line 570](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L570))

```lean
theorem foldrIdx_eq_foldr_zipIdx : (xs : List α).foldrIdx f i s =
    (xs.zipIdx s).foldr (fun ab => f ab.2 ab.1) i
```

> ## foldlIdx

`List.foldlIdx_nil` (theorem, [line 576](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L576))

```lean
theorem foldlIdx_nil : ([] : List α).foldlIdx f i s = i
```

`List.foldlIdx_cons` (theorem, [line 578](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L578))

```lean
theorem foldlIdx_cons :
    (x :: xs : List α).foldlIdx f i s = foldlIdx f (f s i x) xs (s + 1)
```

`List.foldlIdx_start` (theorem, [line 581](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L581))

```lean
theorem foldlIdx_start :
    (xs : List α).foldlIdx f i s = (xs : List α).foldlIdx (f <| · + s) i
```

`List.foldlIdx_const` (theorem, [line 585](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L585))

```lean
theorem foldlIdx_const : (xs : List α).foldlIdx (Function.const Nat f) i s = xs.foldl f i
```

`List.foldlIdx_eq_foldl_zipIdx` (theorem, [line 588](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L588))

```lean
theorem foldlIdx_eq_foldl_zipIdx : (xs : List α).foldlIdx f i s =
    (xs.zipIdx s).foldl (fun b ab => f ab.2 b ab.1) i
```

> ## findIdxs

`List.findIdxs_nil` (theorem, [line 594](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L594))

```lean
theorem findIdxs_nil : ([] : List α).findIdxs p s = []
```

`List.findIdxs_cons` (theorem, [line 596](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L596))

```lean
theorem findIdxs_cons :
    (x :: xs : List α).findIdxs p s =
    if p x then s :: xs.findIdxs p (s + 1) else xs.findIdxs p (s + 1)
```

`List.findIdxs_singleton` (theorem, [line 601](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L601))

```lean
theorem findIdxs_singleton :
    [x].findIdxs p s = if p x then [s] else []
```

`List.findIdxs_start` (theorem, [line 604](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L604))

```lean
theorem findIdxs_start :
    (xs : List α).findIdxs p s = (xs.findIdxs p).map (· + s)
```

`List.findIdxs_eq_filterMap_zipIdx` (theorem, [line 608](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L608))

```lean
theorem findIdxs_eq_filterMap_zipIdx : (xs : List α).findIdxs p s =
    ((xs.zipIdx s).filterMap fun ab => bif p ab.1 then ab.2 else none)
```

`List.mem_findIdxs_iff_getElem_sub_pos` (theorem, [line 613](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L613))

```lean
theorem mem_findIdxs_iff_getElem_sub_pos :
    i ∈ (xs : List α).findIdxs p s ↔ s ≤ i ∧
    ∃ (hix : i - s < xs.length), p xs[i - s]
```

`List.mem_findIdxs_iff_exists_getElem_pos` (theorem, [line 618](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L618))

```lean
theorem mem_findIdxs_iff_exists_getElem_pos :
    i ∈ (xs : List α).findIdxs p ↔ ∃ (hix : i < xs.length), p xs[i]
```

`List.mem_findIdxs_iff_pos_getElem` (theorem, [line 621](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L621))

```lean
theorem mem_findIdxs_iff_pos_getElem (hi : i < (xs : List α).length) :
    i ∈ xs.findIdxs p ↔ p xs[i]
```

`List.ge_of_mem_findIdxs` (theorem, [line 624](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L624))

```lean
theorem ge_of_mem_findIdxs : ∀ y ∈ (xs : List α).findIdxs p s, s ≤ y
```

`List.lt_add_of_mem_findIdxs` (theorem, [line 626](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L626))

```lean
theorem lt_add_of_mem_findIdxs :
    ∀ y ∈ (xs : List α).findIdxs p s, y < xs.length + s
```

`List.findIdxs_eq_nil_iff` (theorem, [line 629](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L629))

```lean
theorem findIdxs_eq_nil_iff :
    (xs : List α).findIdxs p s = [] ↔ ∀ x ∈ xs, p x = false
```

`List.length_findIdxs` (theorem, [line 633](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L633))

```lean
theorem length_findIdxs : ((xs : List α).findIdxs p s).length = xs.countP p
```

`List.pairwise_findIdxs` (theorem, [line 637](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L637))

```lean
theorem pairwise_findIdxs : ((xs : List α).findIdxs p s).Pairwise (· < ·)
```

`List.isChain_findIdxs` (theorem, [line 641](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L641))

```lean
theorem isChain_findIdxs : ((xs : List α).findIdxs p s).IsChain (· < ·)
```

`List.nodup_findIdxs` (theorem, [line 645](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L645))

```lean
theorem nodup_findIdxs : ((xs : List α).findIdxs p s).Nodup
```

`List.findIdxs_map` (theorem, [line 648](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L648))

```lean
theorem findIdxs_map :
    ((xs : List α).map f).findIdxs p s = xs.findIdxs (p ∘ f) s
```

`List.findIdxs_append` (theorem, [line 653](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L653))

```lean
theorem findIdxs_append :
    ((xs : List α) ++ ys).findIdxs p s = xs.findIdxs p s ++ ys.findIdxs p (s + xs.length)
```

`List.findIdxs_take` (theorem, [line 658](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L658))

```lean
theorem findIdxs_take :
    ((xs : List α).take n).findIdxs p s = (xs.findIdxs p s).take ((xs.take n).countP p)
```

`List.le_getElem_findIdxs` (theorem, [line 663](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L663))

```lean
theorem le_getElem_findIdxs (h : i < ((xs : List α).findIdxs p s).length) :
    s ≤ (xs.findIdxs p s)[i]
```

`List.getElem_findIdxs_lt` (theorem, [line 669](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L669))

```lean
theorem getElem_findIdxs_lt (h : i < ((xs : List α).findIdxs p s).length) :
    (xs.findIdxs p s)[i] < xs.length + s
```

`List.getElem_filter_eq_getElem_getElem_findIdxs_sub` (theorem, [line 674](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L674))

```lean
theorem getElem_filter_eq_getElem_getElem_findIdxs_sub (s : Nat)
    (h : i < ((xs : List α).filter p).length) :
    (xs.filter p)[i] = xs[(xs.findIdxs p s)[i]'(by grind) - s]'(by grind)
```

`List.getElem_filter_eq_getElem_getElem_findIdxs` (theorem, [line 679](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L679))

```lean
theorem getElem_filter_eq_getElem_getElem_findIdxs
    (h : i < ((xs : List α).filter p).length) :
    (xs.filter p)[i] = xs[(xs.findIdxs p)[i]'(by grind)]'(by grind)
```

`List.getElem_getElem_findIdxs_sub` (theorem, [line 686](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L686))

```lean
theorem getElem_getElem_findIdxs_sub (s : Nat)
    (h : i < ((xs : List α).findIdxs p s).length) :
    haveI : (findIdxs p xs s)[i] - s < xs.length := by grind
    p xs[(xs.findIdxs p s)[i] - s]
```

`List.getElem_getElem_findIdxs` (theorem, [line 692](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L692))

```lean
theorem getElem_getElem_findIdxs
    (h : i < ((xs : List α).findIdxs p).length) :
    haveI : (findIdxs p xs)[i] < xs.length := by grind
    p xs[(xs.findIdxs p)[i]]
```

`List.getElem_zero_findIdxs_eq_findIdx_add` (theorem, [line 698](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L698))

```lean
theorem getElem_zero_findIdxs_eq_findIdx_add (h : 0 < ((xs : List α).findIdxs p s).length) :
    (xs.findIdxs p s)[0] = xs.findIdx p + s
```

`List.getElem_zero_findIdxs_eq_findIdx` (theorem, [line 702](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L702))

```lean
theorem getElem_zero_findIdxs_eq_findIdx (h : 0 < ((xs : List α).findIdxs p).length) :
    (xs.findIdxs p)[0] = xs.findIdx p
```

`List.findIdx_add_mem_findIdxs` (theorem, [line 705](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L705))

```lean
theorem findIdx_add_mem_findIdxs (s : Nat)
    (h : (xs : List α).findIdx p < xs.length) : xs.findIdx p + s ∈ xs.findIdxs p s
```

`List.findIdx_mem_findIdxs` (theorem, [line 709](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L709))

```lean
theorem findIdx_mem_findIdxs (h : (xs : List α).findIdx p < xs.length) :
    xs.findIdx p ∈ xs.findIdxs p
```

> ## findIdxsValues

`List.findIdxsValues_eq_zip_filter_findIdxs` (theorem, [line 715](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L715))

```lean
theorem findIdxsValues_eq_zip_filter_findIdxs :
    (xs : List α).findIdxsValues p s = (xs.findIdxs p s).zip (xs.filter p)
```

`List.unzip_findIdxsValues` (theorem, [line 720](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L720))

```lean
theorem unzip_findIdxsValues :
    ((xs : List α).findIdxsValues p s).unzip = (xs.findIdxs p s, xs.filter p)
```

> ## findIdxNth

`List.findIdxNth_nil` (theorem, [line 726](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L726))

```lean
theorem findIdxNth_nil : ([] : List α).findIdxNth p n = 0
```

`List.findIdxNth_cons` (theorem, [line 729](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L729))

```lean
theorem findIdxNth_cons {a : α} :
    (a :: xs).findIdxNth p n =
    if n = 0 then if p a then 0 else xs.findIdxNth p 0 + 1
    else if p a then xs.findIdxNth p (n - 1) + 1
    else xs.findIdxNth p n + 1
```

`List.findIdxNth_cons_zero` (theorem, [line 738](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L738))

```lean
theorem findIdxNth_cons_zero {a : α} :
    (a :: xs).findIdxNth p 0 = if p a then 0 else xs.findIdxNth p 0 + 1
```

`List.findIdxNth_cons_succ` (theorem, [line 741](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L741))

```lean
theorem findIdxNth_cons_succ {a : α} :
    (a :: xs).findIdxNth p (n + 1) =
    if p a then xs.findIdxNth p n + 1 else xs.findIdxNth p (n + 1) + 1
```

`List.findIdxNth_cons_of_neg` (theorem, [line 745](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L745))

```lean
theorem findIdxNth_cons_of_neg {a : α} (h : p a = false) :
    (a :: xs).findIdxNth p n = xs.findIdxNth p n + 1
```

`List.findIdxNth_cons_of_pos` (theorem, [line 748](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L748))

```lean
theorem findIdxNth_cons_of_pos {a : α} (h : p a) :
    (a :: xs).findIdxNth p n = if n = 0 then 0 else
    xs.findIdxNth p (n - 1) + 1
```

`List.findIdxNth_cons_zero_of_pos` (theorem, [line 752](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L752))

```lean
theorem findIdxNth_cons_zero_of_pos {a : α} (h : p a) :
    (a :: xs).findIdxNth p 0 = 0
```

`List.findIdxNth_cons_succ_of_pos` (theorem, [line 755](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L755))

```lean
theorem findIdxNth_cons_succ_of_pos {a : α} (h : p a) :
    (a :: xs).findIdxNth p (n + 1) = xs.findIdxNth p n + 1
```

`List.getElem_findIdxs_eq_findIdxNth_add` (theorem, [line 758](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L758))

```lean
theorem getElem_findIdxs_eq_findIdxNth_add {xs : List α} {h : n < (xs.findIdxs p s).length} :
    (xs.findIdxs p s)[n] = xs.findIdxNth p n + s
```

`List.getElem_findIdxs_eq_findIdxNth` (theorem, [line 763](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L763))

```lean
theorem getElem_findIdxs_eq_findIdxNth {xs : List α} {h : n < (xs.findIdxs p).length} :
    (xs.findIdxs p)[n] = xs.findIdxNth p n
```

`List.pos_findIdxNth_getElem` (theorem, [line 766](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L766))

```lean
theorem pos_findIdxNth_getElem {xs : List α} {h : xs.findIdxNth p n < xs.length} :
    p xs[xs.findIdxNth p n]
```

`List.findIdxNth_zero` (theorem, [line 771](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L771))

```lean
theorem findIdxNth_zero : (xs : List α).findIdxNth p 0 = xs.findIdx p
```

`List.findIdxNth_lt_length_iff` (theorem, [line 775](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L775))

```lean
theorem findIdxNth_lt_length_iff {xs : List α} :
    xs.findIdxNth p n < xs.length ↔ n < xs.countP p
```

`List.findIdxNth_eq_length_iff` (theorem, [line 780](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L780))

```lean
theorem findIdxNth_eq_length_iff {xs : List α} :
    xs.findIdxNth p n = xs.length ↔ xs.countP p ≤ n
```

`List.findIdxNth_le_length` (theorem, [line 785](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L785))

```lean
theorem findIdxNth_le_length {xs : List α} :
    xs.findIdxNth p n ≤ xs.length
```

`List.findIdxNth_lt_length_of_lt_countP` (theorem, [line 788](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L788))

```lean
theorem findIdxNth_lt_length_of_lt_countP {xs : List α} (h : n < xs.countP p) :
    xs.findIdxNth p n < xs.length
```

`List.findIdxNth_eq_length_of_ge_countP` (theorem, [line 791](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L791))

```lean
theorem findIdxNth_eq_length_of_ge_countP {xs : List α} :
    xs.countP p ≤ n → xs.findIdxNth p n = xs.length
```

`List.findIdxNth_le_findIdxNth_iff` (theorem, [line 794](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L794))

```lean
theorem findIdxNth_le_findIdxNth_iff {xs : List α} :
    xs.findIdxNth p n ≤ xs.findIdxNth p m ↔ countP p xs ≤ m ∨ n ≤ m
```

`List.findIdxNth_lt_findIdxNth_iff` (theorem, [line 800](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L800))

```lean
theorem findIdxNth_lt_findIdxNth_iff {xs : List α} :
    xs.findIdxNth p n < xs.findIdxNth p m ↔ n < xs.countP p ∧ n < m
```

`List.findIdxNth_eq_findIdxNth_iff` (theorem, [line 804](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L804))

```lean
theorem findIdxNth_eq_findIdxNth_iff {xs : List α} :
    xs.findIdxNth p n = xs.findIdxNth p m ↔
    (xs.countP p ≤ m ∨ n ≤ m) ∧ (xs.countP p ≤ n ∨ m ≤ n)
```

`List.findIdxNth_lt_findIdxNth_iff_of_lt_countP` (theorem, [line 809](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L809))

```lean
theorem findIdxNth_lt_findIdxNth_iff_of_lt_countP {xs : List α} (hn : n < xs.countP p) :
    xs.findIdxNth p n < xs.findIdxNth p m ↔ n < m
```

`List.findIdxNth_mono` (theorem, [line 813](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L813))

```lean
theorem findIdxNth_mono {xs : List α} (hnm : n ≤ m):
    xs.findIdxNth p n ≤ xs.findIdxNth p m
```

`List.findIdxNth_eq_findIdxNth_iff_of_left_lt_countP` (theorem, [line 817](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L817))

```lean
theorem findIdxNth_eq_findIdxNth_iff_of_left_lt_countP {xs : List α} (hn : n < xs.countP p) :
    xs.findIdxNth p n = xs.findIdxNth p m ↔ n = m
```

`List.findIdxNth_eq_findIdxNth_iff_of_right_lt_countP` (theorem, [line 821](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L821))

```lean
theorem findIdxNth_eq_findIdxNth_iff_of_right_lt_countP {xs : List α} (hm : m < xs.countP p) :
    xs.findIdxNth p n = xs.findIdxNth p m ↔ n = m
```

`List.findIdxNth_eq_findIdxNth_of_ge_countP_ge_countP` (theorem, [line 825](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L825))

```lean
theorem findIdxNth_eq_findIdxNth_of_ge_countP_ge_countP {xs : List α} (hn : xs.countP p ≤ n)
    (hm : xs.countP p ≤ m) : xs.findIdxNth p n = xs.findIdxNth p m
```

> ## idxOf

`List.eraseIdx_idxOf_eq_erase` (theorem, [line 831](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L831))

```lean
theorem eraseIdx_idxOf_eq_erase [BEq α] (a : α) (l : List α) :
    l.eraseIdx (l.idxOf a) = l.erase a
```

`List.idxOf_eq_getD_idxOf?` (theorem, [line 835](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L835))

```lean
theorem idxOf_eq_getD_idxOf? [BEq α] (a : α) (l : List α) :
    l.idxOf a = (l.idxOf? a).getD l.length
```

> ## idxsOf

`List.idxsOf_nil` (theorem, [line 841](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L841))

```lean
theorem idxsOf_nil [BEq α] : ([] : List α).idxsOf x s = []
```

`List.idxsOf_cons` (theorem, [line 843](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L843))

```lean
theorem idxsOf_cons [BEq α] : (x :: xs : List α).idxsOf y s =
    if x == y then s :: xs.idxsOf y (s + 1) else xs.idxsOf y (s + 1)
```

`List.idxsOf_start` (theorem, [line 846](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L846))

```lean
theorem idxsOf_start [BEq α] :
    (xs : List α).idxsOf x s = (xs.idxsOf x).map (· + s)
```

`List.idxsOf_eq_filterMap_zipIdx` (theorem, [line 849](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L849))

```lean
theorem idxsOf_eq_filterMap_zipIdx [BEq α] : (xs : List α).idxsOf x s =
    ((xs.zipIdx s).filterMap fun ab => bif ab.1 == x then ab.2 else none)
```

`List.mem_idxsOf_iff_getElem_sub_pos` (theorem, [line 854](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L854))

```lean
theorem mem_idxsOf_iff_getElem_sub_pos [BEq α] :
    i ∈ (xs : List α).idxsOf x s ↔ s ≤ i ∧
    ∃ (hix : i - s < xs.length), xs[i - s] == x
```

`List.mem_idxsOf_iff_exists_getElem_pos` (theorem, [line 858](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L858))

```lean
theorem mem_idxsOf_iff_exists_getElem_pos [BEq α] :
    i ∈ (xs : List α).idxsOf x ↔ ∃ (hix : i < xs.length), xs[i] == x
```

`List.mem_idxsOf_iff_getElem_pos` (theorem, [line 861](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L861))

```lean
theorem mem_idxsOf_iff_getElem_pos [BEq α] (hi : i < (xs : List α).length) :
    i ∈ xs.idxsOf x ↔ xs[i] == x
```

`List.ge_of_mem_idxsOf` (theorem, [line 864](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L864))

```lean
theorem ge_of_mem_idxsOf [BEq α] : ∀ y ∈ (xs : List α).idxsOf x s, s ≤ y
```

`List.lt_add_of_mem_idxsOf` (theorem, [line 866](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L866))

```lean
theorem lt_add_of_mem_idxsOf [BEq α] :
    ∀ y ∈ (xs : List α).idxsOf x s, y < xs.length + s
```

`List.idxsOf_eq_nil_iff` (theorem, [line 869](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L869))

```lean
theorem idxsOf_eq_nil_iff [BEq α] :
    (xs : List α).idxsOf x s = [] ↔ ∀ y ∈ xs, (y == x) = false
```

`List.length_idxsOf` (theorem, [line 872](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L872))

```lean
theorem length_idxsOf [BEq α] :
    ((xs : List α).idxsOf x s).length = xs.count x
```

`List.pairwise_idxsOf` (theorem, [line 876](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L876))

```lean
theorem pairwise_idxsOf [BEq α] : ((xs : List α).idxsOf x s).Pairwise (· < ·)
```

`List.isChain_idxsOf` (theorem, [line 880](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L880))

```lean
theorem isChain_idxsOf [BEq α] : ((xs : List α).idxsOf x s).IsChain (· < ·)
```

`List.nodup_idxsOf` (theorem, [line 884](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L884))

```lean
theorem nodup_idxsOf [BEq α] : ((xs : List α).idxsOf x s).Nodup
```

`List.idxsOf_map` (theorem, [line 888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L888))

```lean
theorem idxsOf_map [BEq α] {f : β → α} :
    ((xs : List β).map f).idxsOf x s = xs.findIdxs (f · == x) s
```

`List.idxsOf_append` (theorem, [line 892](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L892))

```lean
theorem idxsOf_append [BEq α] :
    ((xs : List α) ++ ys).idxsOf x s = xs.idxsOf x s ++ ys.idxsOf x (s + xs.length)
```

`List.idxsOf_take` (theorem, [line 897](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L897))

```lean
theorem idxsOf_take [BEq α] :
    ((xs : List α).take n).idxsOf x s = (xs.idxsOf x s).take ((xs.take n).count x)
```

`List.le_getElem_idxsOf` (theorem, [line 902](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L902))

```lean
theorem le_getElem_idxsOf [BEq α] (h : i < ((xs : List α).idxsOf x s).length) :
    s ≤ (xs.idxsOf x s)[i]
```

`List.getElem_idxsOf_lt` (theorem, [line 906](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L906))

```lean
theorem getElem_idxsOf_lt [BEq α] (h : i < ((xs : List α).idxsOf x s).length) :
    (xs.idxsOf x s)[i] < xs.length + s
```

`List.getElem_getElem_idxsOf_sub` (theorem, [line 911](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L911))

```lean
theorem getElem_getElem_idxsOf_sub [BEq α] (s : Nat)
    (h : i < ((xs : List α).idxsOf x s).length) :
    haveI : (idxsOf x xs s)[i] - s < xs.length := by grind
    xs[(xs.idxsOf x s)[i] - s] == x
```

`List.getElem_getElem_idxsOf_sub_of_lawful` (theorem, [line 919](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L919))

```lean
theorem getElem_getElem_idxsOf_sub_of_lawful [BEq α] [LawfulBEq α] (s : Nat)
    (h : i < ((xs : List α).idxsOf x s).length) :
    haveI : (idxsOf x xs s)[i] - s < xs.length := by grind
    xs[(xs.idxsOf x s)[i] - s] = x
```

`List.getElem_getElem_idxsOf` (theorem, [line 924](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L924))

```lean
theorem getElem_getElem_idxsOf [BEq α] (h : i < ((xs : List α).idxsOf x).length) :
    haveI : (idxsOf x xs)[i] < xs.length := by grind
    xs[(xs.idxsOf x)[i]] == x
```

`List.getElem_getElem_idxsOf_of_lawful` (theorem, [line 929](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L929))

```lean
theorem getElem_getElem_idxsOf_of_lawful [BEq α] [LawfulBEq α]
    (h : i < ((xs : List α).idxsOf x).length) :
    haveI : (idxsOf x xs)[i] < xs.length := by grind
  xs[(xs.idxsOf x)[i]] = x
```

`List.mem_idxsOf_getElem` (theorem, [line 934](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L934))

```lean
theorem mem_idxsOf_getElem [BEq α] [EquivBEq α] (h : i < (xs : List α).length) :
    i ∈ xs.idxsOf xs[i]
```

`List.getElem_zero_idxsOf_eq_idxOf_add` (theorem, [line 940](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L940))

```lean
theorem getElem_zero_idxsOf_eq_idxOf_add [BEq α] (h : 0 < ((xs : List α).idxsOf x s).length) :
    (xs.idxsOf x s)[0] = xs.idxOf x + s
```

`List.getElem_zero_idxsOf_eq_idxOf` (theorem, [line 944](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L944))

```lean
theorem getElem_zero_idxsOf_eq_idxOf [BEq α] (h : 0 < ((xs : List α).idxsOf x).length) :
    (xs.idxsOf x)[0] = xs.idxOf x
```

`List.idxOf_add_mem_idxsOf` (theorem, [line 947](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L947))

```lean
theorem idxOf_add_mem_idxsOf [BEq α] (s : Nat) (h : (xs : List α).idxOf x < xs.length) :
    xs.idxOf x + s ∈ xs.idxsOf x s
```

`List.idxOf_mem_idxsOf` (theorem, [line 952](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L952))

```lean
theorem idxOf_mem_idxsOf [BEq α] (h : (xs : List α).idxOf x < xs.length) :
    xs.idxOf x ∈ xs.idxsOf x
```

> ## idxOfNth

`List.idxOfNth_nil` (theorem, [line 957](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L957))

```lean
theorem idxOfNth_nil [BEq α] : ([] : List α).idxOfNth x n = 0
```

`List.idxOfNth_cons` (theorem, [line 960](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L960))

```lean
theorem idxOfNth_cons [BEq α] {a : α} :
    (a :: xs).idxOfNth x n =
    if n = 0 then if a == x then 0 else xs.idxOfNth x 0 + 1
    else if a == x then xs.idxOfNth x (n - 1) + 1
    else xs.idxOfNth x n + 1
```

`List.idxOfNth_cons_zero` (theorem, [line 966](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L966))

```lean
theorem idxOfNth_cons_zero [BEq α] {a : α} :
    (a :: xs).idxOfNth x 0 = if a == x then 0 else xs.idxOfNth x 0 + 1
```

`List.idxOfNth_cons_succ` (theorem, [line 969](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L969))

```lean
theorem idxOfNth_cons_succ [BEq α] {a : α} :
    (a :: xs).idxOfNth x (n + 1) =
    if a == x then xs.idxOfNth x n + 1
    else xs.idxOfNth x (n + 1) + 1
```

`List.idxOfNth_cons_of_not_beq` (theorem, [line 974](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L974))

```lean
theorem idxOfNth_cons_of_not_beq {a : α} [BEq α] (h : (a == x) = false) :
    (a :: xs).idxOfNth x n = xs.idxOfNth x n + 1
```

`List.idxOfNth_cons_of_beq` (theorem, [line 977](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L977))

```lean
theorem idxOfNth_cons_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).idxOfNth x n = if n = 0 then 0 else xs.idxOfNth x (n - 1) + 1
```

`List.idxOfNth_cons_zero_of_beq` (theorem, [line 980](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L980))

```lean
theorem idxOfNth_cons_zero_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).idxOfNth x 0 = 0
```

`List.idxOfNth_cons_succ_of_beq` (theorem, [line 983](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L983))

```lean
theorem idxOfNth_cons_succ_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).idxOfNth x (n + 1) = xs.idxOfNth x n + 1
```

`List.getElem_idxOf_eq_idxOfNth_add` (theorem, [line 986](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L986))

```lean
theorem getElem_idxOf_eq_idxOfNth_add {xs : List α} [BEq α] {h : n < (xs.idxsOf x s).length} :
    (xs.idxsOf x s)[n] = xs.idxOfNth x n + s
```

`List.getElem_idxOf_eq_idxOfNth` (theorem, [line 991](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L991))

```lean
theorem getElem_idxOf_eq_idxOfNth {xs : List α} [BEq α] {h : n < (xs.idxsOf x).length} :
    (xs.idxsOf x)[n] = xs.idxOfNth x n
```

`List.getElem_idxOfNth_beq` (theorem, [line 994](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L994))

```lean
theorem getElem_idxOfNth_beq {xs : List α} [BEq α] {h : xs.idxOfNth x n < xs.length} :
    xs[xs.idxOfNth x n] == x
```

`List.getElem_idxOfNth_eq` (theorem, [line 1000](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1000))

```lean
theorem getElem_idxOfNth_eq {xs : List α} [BEq α] [LawfulBEq α] {h : xs.idxOfNth x n < xs.length} :
    xs[xs.idxOfNth x n] = x
```

`List.idxOfNth_zero` (theorem, [line 1003](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1003))

```lean
theorem idxOfNth_zero [BEq α] : (xs : List α).idxOfNth x 0 = xs.idxOf x
```

`List.idxOfNth_lt_length_iff` (theorem, [line 1007](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1007))

```lean
theorem idxOfNth_lt_length_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n < xs.length ↔ n < xs.count x
```

`List.idxOfNth_eq_length_iff` (theorem, [line 1011](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1011))

```lean
theorem idxOfNth_eq_length_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n = xs.length ↔ xs.count x ≤ n
```

`List.idxOfNth_le_length` (theorem, [line 1014](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1014))

```lean
theorem idxOfNth_le_length [BEq α] {xs : List α} :
    xs.idxOfNth x n ≤ xs.length
```

`List.idxOfNth_lt_length_of_lt_count` (theorem, [line 1019](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1019))

```lean
theorem idxOfNth_lt_length_of_lt_count {xs : List α} [BEq α] :
    n < xs.count x → xs.idxOfNth x n < xs.length
```

`List.idxOfNth_eq_length_of_ge_count` (theorem, [line 1022](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1022))

```lean
theorem idxOfNth_eq_length_of_ge_count {xs : List α} [BEq α] :
    xs.count x ≤ n → xs.idxOfNth x n = xs.length
```

`List.idxOfNth_lt_idxOfNth_iff` (theorem, [line 1025](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1025))

```lean
theorem idxOfNth_lt_idxOfNth_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n < xs.idxOfNth x m ↔ n < xs.count x ∧ n < m
```

`List.idxOfNth_eq_idxOfNth_iff` (theorem, [line 1028](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1028))

```lean
theorem idxOfNth_eq_idxOfNth_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n = xs.idxOfNth x m ↔
    (xs.count x ≤ m ∨ n ≤ m) ∧ (xs.count x ≤ n ∨ m ≤ n)
```

`List.idxOfNth_lt_idxOfNth_iff_of_lt_count` (theorem, [line 1032](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1032))

```lean
theorem idxOfNth_lt_idxOfNth_iff_of_lt_count [BEq α] {xs : List α} (hn : n < xs.count x) :
    xs.idxOfNth x n < xs.idxOfNth x m ↔ n < m
```

`List.idxOfNth_mono` (theorem, [line 1035](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1035))

```lean
theorem idxOfNth_mono [BEq α] {xs : List α} (hnm : n ≤ m):
    xs.idxOfNth x n ≤ xs.idxOfNth x m
```

`List.idxOfNth_eq_idxOfNth_iff_of_left_lt_count` (theorem, [line 1038](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1038))

```lean
theorem idxOfNth_eq_idxOfNth_iff_of_left_lt_count [BEq α] {xs : List α}
    (hn : n < xs.count x) : xs.idxOfNth x n = xs.idxOfNth x m ↔ n = m
```

`List.idxOfNth_eq_idxOfNth_iff_of_right_lt_count` (theorem, [line 1042](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1042))

```lean
theorem idxOfNth_eq_idxOfNth_iff_of_right_lt_count [BEq α] {xs : List α}
    (hm : m < xs.count x) : xs.idxOfNth x n = xs.idxOfNth x m ↔ n = m
```

`List.idxOfNth_eq_idxOfNth_of_ge_countP_ge_countP` (theorem, [line 1046](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1046))

```lean
theorem idxOfNth_eq_idxOfNth_of_ge_countP_ge_countP [BEq α] {xs : List α}
    (hn : xs.count x ≤ n) (hm : xs.count x ≤ m) : xs.idxOfNth x n = xs.idxOfNth x m
```

> ## countPBefore

`List.countPBefore_nil` (theorem, [line 1052](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1052))

```lean
theorem countPBefore_nil : ([] : List α).countPBefore p n = 0
```

`List.countPBefore_cons` (theorem, [line 1055](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1055))

```lean
theorem countPBefore_cons {a : α} :
    (a :: xs).countPBefore p i =
    if i = 0 then 0 else if p a then xs.countPBefore p (i - 1) + 1
    else xs.countPBefore p (i - 1)
```

`List.countPBefore_cons_zero` (theorem, [line 1063](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1063))

```lean
theorem countPBefore_cons_zero {a : α} :
    (a :: xs).countPBefore p 0 = 0
```

`List.countPBefore_cons_succ` (theorem, [line 1066](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1066))

```lean
theorem countPBefore_cons_succ {a : α} :
    (a :: xs).countPBefore p (i + 1) =
    if p a then xs.countPBefore p i + 1 else xs.countPBefore p i
```

`List.countPBefore_zero` (theorem, [line 1070](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1070))

```lean
theorem countPBefore_zero :
    (xs : List α).countPBefore p 0 = 0
```

`List.countPBefore_succ` (theorem, [line 1074](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1074))

```lean
theorem countPBefore_succ :
    (xs : List α).countPBefore p (i + 1) =
    if h : xs = [] then 0
    else if p (xs.head h) then xs.tail.countPBefore p i + 1
    else xs.tail.countPBefore p i
```

`List.countPBefore_cons_succ_of_neg` (theorem, [line 1080](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1080))

```lean
theorem countPBefore_cons_succ_of_neg {a : α} (h : p a = false) :
    (a :: xs).countPBefore p (i + 1) = xs.countPBefore p i
```

`List.countPBefore_cons_succ_of_pos` (theorem, [line 1083](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1083))

```lean
theorem countPBefore_cons_succ_of_pos {a : α} (h : p a) :
    (a :: xs).countPBefore p (i + 1) = xs.countPBefore p i + 1
```

`List.countPBefore_eq_countP_take` (theorem, [line 1086](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1086))

```lean
theorem countPBefore_eq_countP_take : (xs : List α).countPBefore p i = (xs.take i).countP p
```

`List.countPBefore_of_ge_length` (theorem, [line 1089](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1089))

```lean
theorem countPBefore_of_ge_length {xs : List α} (hi : xs.length ≤ i) :
    xs.countPBefore p i = xs.countP p
```

`List.countPBefore_length` (theorem, [line 1093](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1093))

```lean
theorem countPBefore_length {xs : List α} :
    xs.countPBefore p xs.length = xs.countP p
```

`List.findIdxNth_countPBefore_of_lt_length_of_pos` (theorem, [line 1097](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1097))

```lean
theorem findIdxNth_countPBefore_of_lt_length_of_pos {xs : List α} {h : i < xs.length}
    (hip : p xs[i]) : xs.findIdxNth p (xs.countPBefore p i) = i
```

`List.countPBefore_findIdxNth_of_lt_countP` (theorem, [line 1102](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1102))

```lean
theorem countPBefore_findIdxNth_of_lt_countP {xs : List α} :
    n < xs.countP p → xs.countPBefore p (xs.findIdxNth p n) = n
```

`List.pos_iff_exists_findIdxNth` (theorem, [line 1106](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1106))

```lean
theorem pos_iff_exists_findIdxNth {xs : List α} {h : i < xs.length} :
    p xs[i] ↔ ∃ n, xs.findIdxNth p n = i
```

`List.countPBefore_le_countP` (theorem, [line 1109](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1109))

```lean
theorem countPBefore_le_countP {xs : List α} (p : α → Bool) :
    xs.countPBefore p i ≤ xs.countP p
```

`List.countPBefore_mono` (theorem, [line 1114](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1114))

```lean
theorem countPBefore_mono {xs : List α} (hij : i ≤ j) :
    xs.countPBefore p i ≤ xs.countPBefore p j
```

`List.countPBefore_lt_countP_of_lt_length_of_pos` (theorem, [line 1119](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1119))

```lean
theorem countPBefore_lt_countP_of_lt_length_of_pos {xs : List α} {h : i < xs.length}
    (hip : p xs[i]) : xs.countPBefore p i < xs.countP p
```

> ## countBefore

`List.countBefore_nil` (theorem, [line 1127](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1127))

```lean
theorem countBefore_nil [BEq α] : ([] : List α).countBefore x i = 0
```

`List.countBefore_cons` (theorem, [line 1130](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1130))

```lean
theorem countBefore_cons [BEq α] {a : α} :
    (a :: xs).countBefore x i =
    if i = 0 then 0 else if a == x then xs.countBefore x (i - 1) + 1
    else xs.countBefore x (i - 1)
```

`List.countBefore_zero` (theorem, [line 1135](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1135))

```lean
theorem countBefore_zero [BEq α] : (xs : List α).countBefore p 0 = 0
```

`List.countBefore_cons_succ` (theorem, [line 1137](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1137))

```lean
theorem countBefore_cons_succ {a : α} [BEq α] :
    (a :: xs).countBefore x (i + 1) = xs.countBefore x i + if a == x then 1 else 0
```

`List.countBefore_cons_succ_of_not_beq` (theorem, [line 1140](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1140))

```lean
theorem countBefore_cons_succ_of_not_beq [BEq α] {a : α} (h : (a == x) = false):
    (a :: xs).countBefore x (i + 1) = xs.countBefore x i
```

`List.countBefore_cons_succ_of_beq` (theorem, [line 1143](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1143))

```lean
theorem countBefore_cons_succ_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).countBefore x (i + 1) = xs.countBefore x i + 1
```

`List.countBefore_eq_count_take` (theorem, [line 1146](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1146))

```lean
theorem countBefore_eq_count_take [BEq α] :
    (xs : List α).countBefore x i = (xs.take i).count x
```

`List.countBefore_idxOfNth_of_lt_count` (theorem, [line 1151](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1151))

```lean
theorem countBefore_idxOfNth_of_lt_count [BEq α] {xs : List α} (hn : n < xs.count x) :
     xs.countBefore x (xs.idxOfNth x n) = n
```

`List.idxOfNth_countBefore_of_lt_length_of_beq` (theorem, [line 1155](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1155))

```lean
theorem idxOfNth_countBefore_of_lt_length_of_beq [BEq α] {xs : List α} {h : i < xs.length}
    (hip : xs[i] == x) : xs.idxOfNth x (xs.countBefore x i) = i
```

`List.idxOfNth_countBefore_getElem` (theorem, [line 1160](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1160))

```lean
theorem idxOfNth_countBefore_getElem [BEq α] [ReflBEq α] {xs : List α}
    {h : i < xs.length} : xs.idxOfNth xs[i] (xs.countBefore xs[i] i) = i
```

`List.beq_iff_exists_findIdxNth` (theorem, [line 1164](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1164))

```lean
theorem beq_iff_exists_findIdxNth [BEq α] {xs : List α} {h : i < xs.length} :
    xs[i] == x ↔ ∃ n, xs.idxOfNth x n = i
```

`List.countBefore_le_count` (theorem, [line 1167](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1167))

```lean
theorem countBefore_le_count [BEq α] {xs : List α} :
    xs.countBefore x i ≤ xs.count x
```

`List.countBefore_lt_count_of_lt_length_of_beq` (theorem, [line 1171](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1171))

```lean
theorem countBefore_lt_count_of_lt_length_of_beq [BEq α] {xs : List α} {h : i < xs.length}
    (hip : xs[i] == x) : xs.countBefore x i < xs.count x
```

`List.countBefore_lt_count_getElem` (theorem, [line 1176](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1176))

```lean
theorem countBefore_lt_count_getElem [BEq α] [ReflBEq α] {xs : List α} {h : i < xs.length} :
    xs.countBefore xs[i] i < xs.count xs[i]
```

`List.countBefore_of_ge_length` (theorem, [line 1182](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1182))

```lean
theorem countBefore_of_ge_length [BEq α] {xs : List α} (hi : xs.length ≤ i) :
    xs.countBefore x i = xs.count x
```

> ## insertP

`List.insertP_loop` (theorem, [line 1187](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1187))

```lean
theorem insertP_loop (a : α) (l r : List α) :
    insertP.loop p a l r = reverseAux r (insertP p a l)
```

`List.insertP_nil` (theorem, [line 1192](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1192))

```lean
theorem insertP_nil (p : α → Bool) (a) : insertP p a [] = [a]
```

`List.insertP_cons_pos` (theorem, [line 1194](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1194))

```lean
theorem insertP_cons_pos (p : α → Bool) (a b l) (h : p b) :
    insertP p a (b :: l) = a :: b :: l
```

`List.insertP_cons_neg` (theorem, [line 1198](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1198))

```lean
theorem insertP_cons_neg (p : α → Bool) (a b l) (h : ¬ p b) :
    insertP p a (b :: l) = b :: insertP p a l
```

`List.length_insertP` (theorem, [line 1202](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1202))

```lean
theorem length_insertP (p : α → Bool) (a l) : (insertP p a l).length = l.length + 1
```

`List.mem_insertP` (theorem, [line 1206](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1206))

```lean
theorem mem_insertP (p : α → Bool) (a l) : a ∈ insertP p a l
```

> ## dropPrefix?, dropSuffix?, dropInfix?

`List.dropPrefix?_nil` (theorem, [line 1214](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1214))

```lean
theorem dropPrefix?_nil [BEq α] {p : List α} : dropPrefix? p [] = some p
```

`List.dropPrefix?_eq_some_iff` (theorem, [line 1217](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1217))

```lean
theorem dropPrefix?_eq_some_iff [BEq α] {l p s : List α} :
    dropPrefix? l p = some s ↔ ∃ p', l = p' ++ s ∧ p' == p
```

`List.dropPrefix?_append_of_beq` (theorem, [line 1237](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1237))

```lean
theorem dropPrefix?_append_of_beq [BEq α] {l₁ l₂ : List α} (p : List α) (h : l₁ == l₂) :
    dropPrefix? (l₁ ++ p) l₂ = some p
```

`List.dropSuffix?_eq_some_iff` (theorem, [line 1241](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1241))

```lean
theorem dropSuffix?_eq_some_iff [BEq α] {l p s : List α} :
    dropSuffix? l s = some p ↔ ∃ s', l = p ++ s' ∧ s' == s
```

`List.dropSuffix?_nil` (theorem, [line 1252](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1252))

```lean
theorem dropSuffix?_nil [BEq α] {s : List α} : dropSuffix? s [] = some s
```

`List.dropInfix?_go_eq_some_iff` (theorem, [line 1255](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1255))

```lean
theorem dropInfix?_go_eq_some_iff [BEq α] {i l acc p s : List α} :
    dropInfix?.go i l acc = some (p, s) ↔ ∃ p',
      p = acc.reverse ++ p' ∧
      -- `i` is an infix up to `==`
      (∃ i', l = p' ++ i' ++ s ∧ i' == i) ∧
        -- and there is no shorter prefix for which that is the case
        (∀ p'' i'' s'', l = p'' ++ i'' ++ s'' → i'' == i → p''.length ≥ p'.length)
```

`List.dropInfix?_eq_some_iff` (theorem, [line 1322](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1322))

```lean
theorem dropInfix?_eq_some_iff [BEq α] {l i p s : List α} :
    dropInfix? l i = some (p, s) ↔
      -- `i` is an infix up to `==`
      (∃ i', l = p ++ i' ++ s ∧ i' == i) ∧
        -- and there is no shorter prefix for which that is the case
        (∀ p' i' s', l = p' ++ i' ++ s' → i' == i → p'.length ≥ p.length)
```

`List.dropInfix?_nil` (theorem, [line 1332](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1332))

```lean
theorem dropInfix?_nil [BEq α] {s : List α} : dropInfix? s [] = some ([], s)
```

> ## IsPrefixOf?, IsSuffixOf?

`List.isSome_isPrefixOf?_eq_isPrefixOf` (theorem, [line 1337](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1337))

```lean
theorem isSome_isPrefixOf?_eq_isPrefixOf [BEq α] (xs ys : List α) :
    (xs.isPrefixOf? ys).isSome = xs.isPrefixOf ys
```

`List.isPrefixOf?_eq_some_iff_append_eq` (theorem, [line 1346](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1346))

```lean
theorem isPrefixOf?_eq_some_iff_append_eq [BEq α] [LawfulBEq α] {xs ys zs : List α} :
    xs.isPrefixOf? ys = some zs ↔ xs ++ zs = ys
```

`List.append_eq_of_isPrefixOf?_eq_some` (theorem, [line 1352](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1352))

```lean
theorem append_eq_of_isPrefixOf?_eq_some [BEq α] [LawfulBEq α] {xs ys zs : List α}
    (h : xs.isPrefixOf? ys = some zs) : xs ++ zs = ys
```

`List.isSome_isSuffixOf?_eq_isSuffixOf` (theorem, [line 1355](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1355))

```lean
theorem isSome_isSuffixOf?_eq_isSuffixOf [BEq α] (xs ys : List α) :
    (xs.isSuffixOf? ys).isSome = xs.isSuffixOf ys
```

`List.isSuffixOf?_eq_some_iff_append_eq` (theorem, [line 1359](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1359))

```lean
theorem isSuffixOf?_eq_some_iff_append_eq [BEq α] [LawfulBEq α] {xs ys zs : List α} :
    xs.isSuffixOf? ys = some zs ↔ zs ++ xs = ys
```

`List.append_eq_of_isSuffixOf?_eq_some` (theorem, [line 1372](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1372))

```lean
theorem append_eq_of_isSuffixOf?_eq_some [BEq α] [LawfulBEq α] {xs ys zs : List α}
    (h : xs.isSuffixOf? ys = some zs) : zs ++ xs = ys
```

> ## finRange

`List.get_finRange` (theorem, [line 1377](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1377))

```lean
theorem get_finRange (i : Fin (finRange n).length) :
    (finRange n).get i = Fin.cast length_finRange i
```

`List.finRange_eq_nil_iff` (theorem, [line 1381](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1381))

```lean
theorem finRange_eq_nil_iff : finRange n = [] ↔ n = 0
```

`List.finRange_eq_pmap_range` (theorem, [line 1384](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1384))

```lean
theorem finRange_eq_pmap_range : finRange n = (range n).pmap Fin.mk (by simp)
```

`List.map_get_finRange` (theorem, [line 1388](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1388))

```lean
theorem map_get_finRange (l : List α) : (finRange l.length).map l.get = l
```

`List.map_getElem_finRange` (theorem, [line 1392](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1392))

```lean
theorem map_getElem_finRange (l : List α) : (finRange l.length).map (l[·.1]) = l
```

`List.map_coe_finRange_eq_range` (theorem, [line 1396](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1396))

```lean
theorem map_coe_finRange_eq_range : (finRange n).map (↑·) = List.range n
```

> ## sum/prod

`List.prod_one_cons` (theorem, [line 1401](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1401))

```lean
theorem prod_one_cons [Mul α] [One α] [Std.LawfulLeftIdentity (α := α) (· * ·) 1] {l : List α} :
    (1 :: l).prod = l.prod
```

`List.prod_pair` (theorem, [line 1404](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1404))

```lean
theorem prod_pair [Mul α] [One α] [Std.LawfulRightIdentity (α := α) (· * ·) 1] {a b : α} :
  [a, b].prod = a * b
```

`List.prod_concat` (theorem, [line 1407](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1407))

```lean
theorem prod_concat [Mul α] [One α] [Std.LawfulIdentity (α := α) (· * ·) 1]
    [Std.Associative (α := α) (· * ·)] {l : List α} {a : α} :
    (l.concat a).prod = l.prod * a
```

`List.prod_flatten` (theorem, [line 1412](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1412))

```lean
theorem prod_flatten [Mul α] [One α] [Std.LawfulIdentity (α := α) (· * ·) 1]
    [Std.Associative (α := α) (· * ·)] {l : List (List α)} :
    l.flatten.prod = (l.map prod).prod
```

`List.sum_zero_cons` (theorem, [line 1417](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1417))

```lean
theorem sum_zero_cons [Add α] [Zero α] [Std.LawfulLeftIdentity (α := α) (· + ·) 0] {l : List α} :
    (0 :: l).sum = l.sum
```

`List.sum_pair` (theorem, [line 1420](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1420))

```lean
theorem sum_pair [Add α] [Zero α] [Std.LawfulRightIdentity (α := α) (· + ·) 0] {a b : α} :
  [a, b].sum = a + b
```

`List.sum_concat` (theorem, [line 1423](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1423))

```lean
theorem sum_concat [Add α] [Zero α] [Std.LawfulIdentity (α := α) (· + ·) 0]
    [Std.Associative (α := α) (· + ·)] {l : List α} {a : α} :
    (l.concat a).sum = l.sum + a
```

`List.sum_flatten` (theorem, [line 1428](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1428))

```lean
theorem sum_flatten [Add α] [Zero α] [Std.LawfulIdentity (α := α) (· + ·) 0]
    [Std.Associative (α := α) (· + ·)] {l : List (List α)} :
    l.flatten.sum = (l.map sum).sum
```

`List.sum_take_add_sum_drop` (theorem, [line 1434](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1434))

```lean
theorem sum_take_add_sum_drop [Add α] [Zero α]
    [Std.LawfulIdentity (α := α) (· + ·) 0] [Std.Associative (α := α) (· + ·)]
    (l : List α) (n : Nat) :
    (l.take n).sum + (l.drop n).sum = l.sum
```

`List.prod_take_mul_prod_drop` (theorem, [line 1441](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1441))

```lean
theorem prod_take_mul_prod_drop [Mul α] [One α]
    [Std.LawfulIdentity (α := α) (· * ·) 1] [Std.Associative (α := α) (· * ·)]
    (l : List α) (n : Nat) :
    (l.take n).prod * (l.drop n).prod = l.prod
```

`List.take_succ_drop` (theorem, [line 1447](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1447))

```lean
theorem take_succ_drop {l : List α} {n stop : Nat}
    (h : n < l.length - stop) :
    (l.drop stop |>.take (n + 1)) = (l.drop stop |>.take n) ++ [l[stop + n]'(by omega)]
```

> ## max!/min!

`List.max!_eq_max?_getD` (theorem, [line 1456](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1456))

```lean
theorem max!_eq_max?_getD [Inhabited α] {l : List α} [Max α] :
    l.max! = (l.max?).getD (default : α)
```

`List.max!_eq_max_of_ne_nil` (theorem, [line 1459](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1459))

```lean
theorem max!_eq_max_of_ne_nil [Inhabited α] [Max α] (l : List α) (hl : l ≠ []) :
    l.max! = l.max hl
```

`List.max!_nil` (theorem, [line 1466](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1466))

```lean
theorem max!_nil [Inhabited α] [Max α] : ([] : List α).max! = default
```

`List.min!_eq_min?_getD` (theorem, [line 1469](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1469))

```lean
theorem min!_eq_min?_getD [Inhabited α] {l : List α} [Min α] :
    l.min! = (l.min?).getD (default : α)
```

`List.min!_eq_min_of_ne_nil` (theorem, [line 1472](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1472))

```lean
theorem min!_eq_min_of_ne_nil [Inhabited α] [Min α] (l : List α) (hl : l ≠ []) :
    l.min! = l.min hl
```

`List.min!_nil` (theorem, [line 1479](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1479))

```lean
theorem min!_nil [Inhabited α] [Min α] : ([] : List α).min! = default
```

> ## swapAt

`List.swapAt_def` (theorem, [line 1483](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1483))

```lean
theorem swapAt_def : swapAt xs i v = (xs[i]?.getD v, xs.set i v)
```

> ## swap

`List.swap_nil` (theorem, [line 1487](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1487))

```lean
theorem swap_nil : ([] : List α).swap i j = []
```

`List.swap_cons` (theorem, [line 1489](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1489))

```lean
theorem swap_cons :
    (a :: xs).swap (i + 1) (j + 1) = a :: xs.swap i j
```

`List.swap_cons_zero_left` (theorem, [line 1492](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1492))

```lean
theorem swap_cons_zero_left :
    (a :: xs).swap 0 (j + 1) = xs[j]?.getD a :: xs.set j a
```

`List.swap_cons_zero_right` (theorem, [line 1495](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1495))

```lean
theorem swap_cons_zero_right :
    (a :: xs).swap (i + 1) 0 = xs[i]?.getD a :: xs.set i a
```

`List.swap_eq` (theorem, [line 1498](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1498))

```lean
theorem swap_eq {xs : List α}  :
    xs.swap i j = if h : i < xs.length ∧ j < xs.length then
    (xs.set i xs[j]).set j xs[i] else xs
```

`List.swap_eq_of_ge_left` (theorem, [line 1505](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1505))

```lean
theorem swap_eq_of_ge_left {xs : List α} (h : xs.length ≤ i) : xs.swap i j = xs
```

`List.swap_eq_of_ge_right` (theorem, [line 1508](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1508))

```lean
theorem swap_eq_of_ge_right {xs : List α} (h : xs.length ≤ j) : xs.swap i j = xs
```

`List.swap_eq_of_lt` (theorem, [line 1511](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1511))

```lean
theorem swap_eq_of_lt {xs : List α} (hi :  i < xs.length) (hj : j < xs.length) :
    xs.swap i j = (xs.set i xs[j]).set j xs[i]
```

`List.swap_self` (theorem, [line 1515](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1515))

```lean
theorem swap_self {xs : List α} {i : Nat} : xs.swap i i = xs
```

`List.swap_comm` (theorem, [line 1520](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1520))

```lean
theorem swap_comm {xs : List α} {i j : Nat} : xs.swap i j = xs.swap j i
```

`List.length_swap` (theorem, [line 1530](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1530))

```lean
theorem length_swap {xs : List α} : (xs.swap i j).length = xs.length
```

`List.getElem_swap_left` (theorem, [line 1537](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1537))

```lean
theorem getElem_swap_left {xs : List α} {i j : Nat} (hi : i < (xs.swap i j).length) :
    (xs.swap i j)[i] = if hj : j < xs.length then xs[j] else xs[i]'(length_swap ▸ hi)
```

`List.getElem_swap_right` (theorem, [line 1544](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1544))

```lean
theorem getElem_swap_right {xs : List α} {i j : Nat} (hj : j < (xs.swap i j).length) :
    (xs.swap i j)[j] = if hi : i < xs.length then xs[i] else xs[j]'(length_swap ▸ hj)
```

`List.getElem_swap_of_ne` (theorem, [line 1548](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1548))

```lean
theorem getElem_swap_of_ne {xs : List α} {i j k : Nat} (hik : k ≠ i) (hjk : k ≠ j)
    (hk : k < (xs.swap i j).length) : (xs.swap i j)[k] = xs[k]'(length_swap ▸ hk)
```

`List.getElem_swap_left_of_lt` (theorem, [line 1556](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1556))

```lean
theorem getElem_swap_left_of_lt {xs : List α} {i j : Nat} (hj : j < xs.length)
    (hi : i < (xs.swap i j).length) : (xs.swap i j)[i] = xs[j]
```

`List.getElem_swap_right_of_lt` (theorem, [line 1560](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1560))

```lean
theorem getElem_swap_right_of_lt {xs : List α} {i j : Nat} (hi : i < xs.length)
    (hj : j < (xs.swap i j).length) : (xs.swap i j)[j] = xs[i]
```

`List.getElem_swap` (theorem, [line 1565](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1565))

```lean
theorem getElem_swap {xs : List α} {i j k : Nat}
    (hk : k < (xs.swap i j).length) : (xs.swap i j)[k] =
    if h₁ : k = i ∧ j < xs.length then xs[j] else if h₂ : k = j ∧ i < xs.length then xs[i]
    else xs[k]'(length_swap ▸ hk)
```

`List.swap_swap` (theorem, [line 1576](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1576))

```lean
theorem swap_swap {xs : List α} {i j : Nat} : (xs.swap i j).swap i j = xs
```

`List.swap_swap_flip` (theorem, [line 1579](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean#L1579))

```lean
theorem swap_swap_flip {xs : List α} {i j : Nat} :
    (xs.swap i j).swap j i = xs
```

## Depends on

- [Additional definitions on `ForInStep`](../../../../control/forinstep/basic.md)
- [Definitions on `List`](basic.md)

## Proof depends on

- [Additional theorems on `ForInStep`](../../../../control/forinstep/lemmas.md)

## Sources

- [Batteries/Data/List/Lemmas.lean at 5da06888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/List/Lemmas.lean)
- [Declaration ledger](../../../../../../sources/batteries/Batteries.Data.List.Lemmas.json)
