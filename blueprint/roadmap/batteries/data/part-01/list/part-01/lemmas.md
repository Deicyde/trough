---
catalog: module
lean: List.instNeZeroNatLengthCons, List.isEmpty_append, List.count_getElem_take_succ, List.count_getElem_take_lt_count, List.any_congr_mem, List.find?_zipIdx, List.next?_nil, List.next?_cons, List.infix_iff_exists_suffix_take, List.dropLast_eq_eraseIdx, List.set_eq_modify, List.set_eq_take_cons_drop, List.modify_eq_set_getElem?, List.modify_eq_set_get, List.getElem?_set_eq_of_lt, List.getElem?_set_of_lt, List.getElem?_set_of_lt', List.length_tail_add_one, List.extractP_eq_find?_eraseP, List.erase_eq_self_iff_forall_bne, List.removeAll_notin, List.removeAll_cons_notin, List.removeAll_cons_notin_rest, List.eraseDupsBy_sublist, List.eraseDups_sublist, List.nodup_eraseDups, List.replaceF_nil, List.replaceF_cons, List.replaceF_cons_of_some, List.replaceF_cons_of_none, List.replaceF_of_forall_none, List.exists_of_replaceF, List.exists_or_eq_self_of_replaceF, List.length_replaceF, List.disjoint_symm, List.disjoint_comm, List.disjoint_left, List.disjoint_right, List.disjoint_iff_ne, List.disjoint_of_subset_left, List.disjoint_of_subset_right, List.disjoint_of_disjoint_cons_left, List.disjoint_of_disjoint_cons_right, List.disjoint_nil_left, List.disjoint_nil_right, List.singleton_disjoint, List.disjoint_singleton, List.disjoint_append_left, List.disjoint_append_right, List.disjoint_cons_left, List.disjoint_cons_right, List.disjoint_of_disjoint_append_left_left, List.disjoint_of_disjoint_append_left_right, List.disjoint_of_disjoint_append_right_left, List.disjoint_of_disjoint_append_right_right, List.union_def, List.nil_union, List.cons_union, List.mem_union_iff, List.inter_def, List.mem_inter_iff, List.pair_mem_product, List.forIn_eq_bindList, List.mapM_eq_ok_iff_forall₂, List.exists_mapM_eq_ok_iff, List.mapM_eq_error_iff, List.mapM_eq_some_iff_forall₂, List.exists_mapM_eq_some_iff, List.isSome_mapM, List.mapM_eq_none_iff, List.allSome_eq_some_iff_forall₂, List.exists_allSome_eq_some_iff, List.isSome_allSome, List.allSome_eq_none_iff, List.diff_nil, List.diff_cons, List.diff_cons_right, List.diff_erase, List.nil_diff, List.cons_diff, List.cons_diff_of_mem, List.cons_diff_of_not_mem, List.diff_eq_foldl, List.diff_append, List.diff_sublist, List.diff_subset, List.mem_diff_of_mem, List.Sublist.diff_right, List.Sublist.erase_diff_erase_sublist, List.disjoint_take_drop, List.pairwise_cons_cons, List.Pairwise.isChain, List.rel_of_isChain_cons_cons, List.IsChain.rel, List.isChain_of_isChain_cons, List.IsChain.of_cons, List.isChain_cons_of_isChain_cons_cons, List.isChain_of_isChain_cons_cons, List.IsChain.imp, List.IsChain.cons_of_imp, List.IsChain.cons_of_imp_of_cons, List.IsChain.cons_of_imp_of_imp, List.isChain_iff_pairwise, List.IsChain.pairwise, List.isChain_iff_getElem, List.IsChain.getElem, List.isChain_range', List.isChain_lt_range', List.filterMap_range_getElem?, List.foldrIdx_nil, List.foldrIdx_cons, List.foldrIdx_start, List.foldrIdx_const, List.foldrIdx_eq_foldr_zipIdx, List.foldlIdx_nil, List.foldlIdx_cons, List.foldlIdx_start, List.foldlIdx_const, List.foldlIdx_eq_foldl_zipIdx, List.findIdxs_nil, List.findIdxs_cons, List.findIdxs_singleton, List.findIdxs_start, List.findIdxs_eq_filterMap_zipIdx, List.mem_findIdxs_iff_getElem_sub_pos, List.mem_findIdxs_iff_exists_getElem_pos, List.mem_findIdxs_iff_pos_getElem, List.ge_of_mem_findIdxs, List.lt_add_of_mem_findIdxs, List.findIdxs_eq_nil_iff, List.length_findIdxs, List.pairwise_findIdxs, List.isChain_findIdxs, List.nodup_findIdxs, List.findIdxs_map, List.findIdxs_append, List.findIdxs_take, List.le_getElem_findIdxs, List.getElem_findIdxs_lt, List.getElem_filter_eq_getElem_getElem_findIdxs_sub, List.getElem_filter_eq_getElem_getElem_findIdxs, List.getElem_getElem_findIdxs_sub, List.getElem_getElem_findIdxs, List.getElem_zero_findIdxs_eq_findIdx_add, List.getElem_zero_findIdxs_eq_findIdx, List.findIdx_add_mem_findIdxs, List.findIdx_mem_findIdxs, List.findIdxsValues_eq_zip_filter_findIdxs, List.unzip_findIdxsValues, List.findIdxNth_nil, List.findIdxNth_cons, List.findIdxNth_cons_zero, List.findIdxNth_cons_succ, List.findIdxNth_cons_of_neg, List.findIdxNth_cons_of_pos, List.findIdxNth_cons_zero_of_pos, List.findIdxNth_cons_succ_of_pos, List.getElem_findIdxs_eq_findIdxNth_add, List.getElem_findIdxs_eq_findIdxNth, List.pos_findIdxNth_getElem, List.findIdxNth_zero, List.findIdxNth_lt_length_iff, List.findIdxNth_eq_length_iff, List.findIdxNth_le_length, List.findIdxNth_lt_length_of_lt_countP, List.findIdxNth_eq_length_of_ge_countP, List.findIdxNth_le_findIdxNth_iff, List.findIdxNth_lt_findIdxNth_iff, List.findIdxNth_eq_findIdxNth_iff, List.findIdxNth_lt_findIdxNth_iff_of_lt_countP, List.findIdxNth_mono, List.findIdxNth_eq_findIdxNth_iff_of_left_lt_countP, List.findIdxNth_eq_findIdxNth_iff_of_right_lt_countP, List.findIdxNth_eq_findIdxNth_of_ge_countP_ge_countP, List.eraseIdx_idxOf_eq_erase, List.idxOf_eq_getD_idxOf?, List.idxsOf_nil, List.idxsOf_cons, List.idxsOf_start, List.idxsOf_eq_filterMap_zipIdx, List.mem_idxsOf_iff_getElem_sub_pos, List.mem_idxsOf_iff_exists_getElem_pos, List.mem_idxsOf_iff_getElem_pos, List.ge_of_mem_idxsOf, List.lt_add_of_mem_idxsOf, List.idxsOf_eq_nil_iff, List.length_idxsOf, List.pairwise_idxsOf, List.isChain_idxsOf, List.nodup_idxsOf, List.idxsOf_map, List.idxsOf_append, List.idxsOf_take, List.le_getElem_idxsOf, List.getElem_idxsOf_lt, List.getElem_getElem_idxsOf_sub, List.getElem_getElem_idxsOf_sub_of_lawful, List.getElem_getElem_idxsOf, List.getElem_getElem_idxsOf_of_lawful, List.mem_idxsOf_getElem, List.getElem_zero_idxsOf_eq_idxOf_add, List.getElem_zero_idxsOf_eq_idxOf, List.idxOf_add_mem_idxsOf, List.idxOf_mem_idxsOf, List.idxOfNth_nil, List.idxOfNth_cons, List.idxOfNth_cons_zero, List.idxOfNth_cons_succ, List.idxOfNth_cons_of_not_beq, List.idxOfNth_cons_of_beq, List.idxOfNth_cons_zero_of_beq, List.idxOfNth_cons_succ_of_beq, List.getElem_idxOf_eq_idxOfNth_add, List.getElem_idxOf_eq_idxOfNth, List.getElem_idxOfNth_beq, List.getElem_idxOfNth_eq, List.idxOfNth_zero, List.idxOfNth_lt_length_iff, List.idxOfNth_eq_length_iff, List.idxOfNth_le_length, List.idxOfNth_lt_length_of_lt_count, List.idxOfNth_eq_length_of_ge_count, List.idxOfNth_lt_idxOfNth_iff, List.idxOfNth_eq_idxOfNth_iff, List.idxOfNth_lt_idxOfNth_iff_of_lt_count, List.idxOfNth_mono, List.idxOfNth_eq_idxOfNth_iff_of_left_lt_count, List.idxOfNth_eq_idxOfNth_iff_of_right_lt_count, List.idxOfNth_eq_idxOfNth_of_ge_countP_ge_countP, List.countPBefore_nil, List.countPBefore_cons, List.countPBefore_cons_zero, List.countPBefore_cons_succ, List.countPBefore_zero, List.countPBefore_succ, List.countPBefore_cons_succ_of_neg, List.countPBefore_cons_succ_of_pos, List.countPBefore_eq_countP_take, List.countPBefore_of_ge_length, List.countPBefore_length, List.findIdxNth_countPBefore_of_lt_length_of_pos, List.countPBefore_findIdxNth_of_lt_countP, List.pos_iff_exists_findIdxNth, List.countPBefore_le_countP, List.countPBefore_mono, List.countPBefore_lt_countP_of_lt_length_of_pos, List.countBefore_nil, List.countBefore_cons, List.countBefore_zero, List.countBefore_cons_succ, List.countBefore_cons_succ_of_not_beq, List.countBefore_cons_succ_of_beq, List.countBefore_eq_count_take, List.countBefore_idxOfNth_of_lt_count, List.idxOfNth_countBefore_of_lt_length_of_beq, List.idxOfNth_countBefore_getElem, List.beq_iff_exists_findIdxNth, List.countBefore_le_count, List.countBefore_lt_count_of_lt_length_of_beq, List.countBefore_lt_count_getElem, List.countBefore_of_ge_length, List.insertP_loop, List.insertP_nil, List.insertP_cons_pos, List.insertP_cons_neg, List.length_insertP, List.mem_insertP, List.dropPrefix?_nil, List.dropPrefix?_eq_some_iff, List.dropPrefix?_append_of_beq, List.dropSuffix?_eq_some_iff, List.dropSuffix?_nil, List.dropInfix?_go_eq_some_iff, List.dropInfix?_eq_some_iff, List.dropInfix?_nil, List.isSome_isPrefixOf?_eq_isPrefixOf, List.isPrefixOf?_eq_some_iff_append_eq, List.append_eq_of_isPrefixOf?_eq_some, List.isSome_isSuffixOf?_eq_isSuffixOf, List.isSuffixOf?_eq_some_iff_append_eq, List.append_eq_of_isSuffixOf?_eq_some, List.get_finRange, List.finRange_eq_nil_iff, List.finRange_eq_pmap_range, List.map_get_finRange, List.map_getElem_finRange, List.map_coe_finRange_eq_range, List.prod_one_cons, List.prod_pair, List.prod_concat, List.prod_flatten, List.sum_zero_cons, List.sum_pair, List.sum_concat, List.sum_flatten, List.sum_take_add_sum_drop, List.prod_take_mul_prod_drop, List.take_succ_drop, List.max!_eq_max?_getD, List.max!_eq_max_of_ne_nil, List.max!_nil, List.min!_eq_min?_getD, List.min!_eq_min_of_ne_nil, List.min!_nil, List.swapAt_def, List.swap_nil, List.swap_cons, List.swap_cons_zero_left, List.swap_cons_zero_right, List.swap_eq, List.swap_eq_of_ge_left, List.swap_eq_of_ge_right, List.swap_eq_of_lt, List.swap_self, List.swap_comm, List.length_swap, List.getElem_swap_left, List.getElem_swap_right, List.getElem_swap_of_ne, List.getElem_swap_left_of_lt, List.getElem_swap_right_of_lt, List.getElem_swap, List.swap_swap, List.swap_swap_flip, List.toChunks_nil, List.toChunks_zero, List.toChunks_eq_take_cons, List.toChunks_of_length_le, List.flatten_toChunks, List.length_toChunks, List.length_pos_of_mem_toChunks, List.length_le_of_mem_toChunks, List.length_getElem_toChunks
statement: formalized
proof: formalized
---

# Lemmas about `List`

`Batteries.Data.List.Lemmas`, in [Batteries/Data/List/Lemmas.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean), by Parikshit Khanna, Jeremy Avigad, Leonardo de Moura, Floris van Doorn, Mario Carneiro.

`List.instNeZeroNatLengthCons` (instance, [line 22](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L22))

```lean
instance instNeZeroNatLengthCons {a : α} {l : List α} : NeZero (a :: l).length
```

> ## isEmpty

`List.isEmpty_append` (theorem, [line 27](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L27))

```lean
theorem isEmpty_append {xs ys : List α} :
    (xs ++ ys).isEmpty = (xs.isEmpty && ys.isEmpty)
```

> ## count

`List.count_getElem_take_succ` (theorem, [line 33](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L33))

```lean
theorem count_getElem_take_succ [BEq α] [EquivBEq α] {xs : List α}
    {i : Nat} {hi} : (xs.take (i + 1)).count xs[i] = (xs.take i).count xs[i] + 1
```

`List.count_getElem_take_lt_count` (theorem, [line 37](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L37))

```lean
theorem count_getElem_take_lt_count [BEq α] [EquivBEq α] {xs : List α}
    {i : Nat} {hi} : (xs.take i).count (xs[i]'hi) < xs.count xs[i]
```

> ## any

`List.any_congr_mem` (theorem, [line 44](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L44))

```lean
theorem any_congr_mem {xs : List α} {p q : α → Bool} (h : ∀ a ∈ xs, p a = q a) :
    xs.any p = xs.any q
```

> ## zip

> ## zipIdx

`List.find?_zipIdx` (theorem, [line 56](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L56))

```lean
theorem find?_zipIdx {xs : List α} {p : α → Bool} {k : Nat} :
    (xs.zipIdx k).find? (fun ⟨x, _⟩ => p x) =
      (xs.findIdx? p).bind fun i => xs[i]?.map (·, i + k)
```

> ## next?

`List.next?_nil` (theorem, [line 69](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L69))

```lean
theorem next?_nil : @next? α [] = none
```

`List.next?_cons` (theorem, [line 70](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L70))

```lean
theorem next?_cons (a l) : @next? α (a :: l) = some (a, l)
```

> ## infix

`List.infix_iff_exists_suffix_take` (theorem, [line 74](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L74))

```lean
theorem infix_iff_exists_suffix_take {p l : List α} :
    p <:+: l ↔ ∃ j ≤ l.length, p <:+ l.take j
```

> ## dropLast

`List.dropLast_eq_eraseIdx` (theorem, [line 84](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L84))

```lean
theorem dropLast_eq_eraseIdx {xs : List α} {i : Nat} (last_idx : i + 1 = xs.length) :
    xs.dropLast = List.eraseIdx xs i
```

> ## set

`List.set_eq_modify` (theorem, [line 91](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L91))

```lean
theorem set_eq_modify (a : α) : ∀ n (l : List α), l.set n a = l.modify n (fun _ => a)
```

`List.set_eq_take_cons_drop` (theorem, [line 96](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L96))

```lean
theorem set_eq_take_cons_drop (a : α) {n l} (h : n < length l) :
    set l n a = take n l ++ a :: drop (n + 1) l
```

`List.modify_eq_set_getElem?` (theorem, [line 100](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L100))

```lean
theorem modify_eq_set_getElem? (f : α → α) :
    ∀ n (l : List α), l.modify n f = ((fun a => l.set n (f a)) <$> l[n]?).getD l
```

`List.modify_eq_set_get` (theorem, [line 107](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L107))

```lean
theorem modify_eq_set_get (f : α → α) {n} {l : List α} (h) :
    l.modify n f = l.set n (f (l.get ⟨n, h⟩))
```

`List.getElem?_set_eq_of_lt` (theorem, [line 111](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L111))

```lean
theorem getElem?_set_eq_of_lt (a : α) {n} {l : List α} (h : n < length l) :
    (set l n a)[n]? = some a
```

`List.getElem?_set_of_lt` (theorem, [line 114](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L114))

```lean
theorem getElem?_set_of_lt (a : α) {m n} (l : List α) (h : n < length l) :
    (set l m a)[n]? = if m = n then some a else l[n]?
```

`List.getElem?_set_of_lt'` (theorem, [line 118](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L118))

```lean
theorem getElem?_set_of_lt' (a : α) {m n} (l : List α) (h : m < length l) :
    (set l m a)[n]? = if m = n then some a else l[n]?
```

> ## tail

`List.length_tail_add_one` (theorem, [line 124](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L124))

```lean
theorem length_tail_add_one (l : List α) (h : 0 < length l) :
    (length (tail l)) + 1 = length l
```

> ## eraseP

`List.extractP_eq_find?_eraseP` (theorem, [line 129](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L129))

```lean
theorem extractP_eq_find?_eraseP
    (l : List α) : extractP p l = (find? p l, eraseP p l)
```

> ## erase

`List.erase_eq_self_iff_forall_bne` (theorem, [line 138](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L138))

```lean
theorem erase_eq_self_iff_forall_bne [BEq α] (a : α) (xs : List α) :
    xs.erase a = xs ↔ ∀ (x : α), x ∈ xs → ¬x == a
```

> ## removeAll

`List.removeAll_notin` (theorem, [line 144](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L144))

```lean
theorem removeAll_notin {α} [DecidableEq α] (xs ys : List α) {y : α} (hy : y ∈ ys) :
   y ∉ List.removeAll xs ys
```

`List.removeAll_cons_notin` (theorem, [line 150](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L150))

```lean
theorem removeAll_cons_notin {α} [DecidableEq α] (xs ys : List α) (y : α) :
   y ∉ List.removeAll xs (y :: ys)
```

`List.removeAll_cons_notin_rest` (theorem, [line 158](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L158))

```lean
theorem removeAll_cons_notin_rest {α} [DecidableEq α] (xs ys : List α) (y : α) :
  ∀ y' ∈ ys, y' ∉ List.removeAll xs (y :: ys)
```

> ## eraseDupsBy, eraseDups

`List.eraseDupsBy_sublist` (theorem, [line 166](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L166))

```lean
theorem eraseDupsBy_sublist {r : α → α → Bool} : ∀ {l : List α}, l.eraseDupsBy r <+ l
```

`List.eraseDups_sublist` (theorem, [line 174](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L174))

```lean
theorem eraseDups_sublist [BEq α] {l : List α} : l.eraseDups <+ l
```

`List.nodup_eraseDups` (theorem, [line 177](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L177))

```lean
theorem nodup_eraseDups [BEq α] [LawfulBEq α] : ∀ {l : List α}, l.eraseDups.Nodup
```

> ## replaceF

`List.replaceF_nil` (theorem, [line 188](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L188))

```lean
theorem replaceF_nil : [].replaceF p = []
```

`List.replaceF_cons` (theorem, [line 190](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L190))

```lean
theorem replaceF_cons (a : α) (l : List α) :
    (a :: l).replaceF p = match p a with
      | none => a :: replaceF p l
      | some a' => a' :: l
```

`List.replaceF_cons_of_some` (theorem, [line 195](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L195))

```lean
theorem replaceF_cons_of_some {l : List α} (p) (h : p a = some a') :
    (a :: l).replaceF p = a' :: l
```

`List.replaceF_cons_of_none` (theorem, [line 199](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L199))

```lean
theorem replaceF_cons_of_none {l : List α} (p) (h : p a = none) :
    (a :: l).replaceF p = a :: l.replaceF p
```

`List.replaceF_of_forall_none` (theorem, [line 202](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L202))

```lean
theorem replaceF_of_forall_none {l : List α} (h : ∀ a, a ∈ l → p a = none) : l.replaceF p = l
```

`List.exists_of_replaceF` (theorem, [line 207](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L207))

```lean
theorem exists_of_replaceF : ∀ {l : List α} {a a'} (_ : a ∈ l) (_ : p a = some a'),
    ∃ a a' l₁ l₂,
      (∀ b ∈ l₁, p b = none) ∧ p a = some a' ∧ l = l₁ ++ a :: l₂ ∧ l.replaceF p = l₁ ++ a' :: l₂
```

`List.exists_or_eq_self_of_replaceF` (theorem, [line 221](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L221))

```lean
theorem exists_or_eq_self_of_replaceF (p) (l : List α) :
    l.replaceF p = l ∨ ∃ a a' l₁ l₂,
      (∀ b ∈ l₁, p b = none) ∧ p a = some a' ∧ l = l₁ ++ a :: l₂ ∧ l.replaceF p = l₁ ++ a' :: l₂
```

`List.length_replaceF` (theorem, [line 231](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L231))

```lean
theorem length_replaceF : length (replaceF f l) = length l
```

> ## disjoint

`List.disjoint_symm` (theorem, [line 236](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L236))

```lean
theorem disjoint_symm (d : Disjoint l₁ l₂) : Disjoint l₂ l₁
```

`List.disjoint_comm` (theorem, [line 238](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L238))

```lean
theorem disjoint_comm : Disjoint l₁ l₂ ↔ Disjoint l₂ l₁
```

`List.disjoint_left` (theorem, [line 240](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L240))

```lean
theorem disjoint_left : Disjoint l₁ l₂ ↔ ∀ ⦃a⦄, a ∈ l₁ → a ∉ l₂
```

`List.disjoint_right` (theorem, [line 242](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L242))

```lean
theorem disjoint_right : Disjoint l₁ l₂ ↔ ∀ ⦃a⦄, a ∈ l₂ → a ∉ l₁
```

`List.disjoint_iff_ne` (theorem, [line 244](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L244))

```lean
theorem disjoint_iff_ne : Disjoint l₁ l₂ ↔ ∀ a ∈ l₁, ∀ b ∈ l₂, a ≠ b
```

`List.disjoint_of_subset_left` (theorem, [line 247](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L247))

```lean
theorem disjoint_of_subset_left (ss : l₁ ⊆ l) (d : Disjoint l l₂) : Disjoint l₁ l₂
```

`List.disjoint_of_subset_right` (theorem, [line 250](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L250))

```lean
theorem disjoint_of_subset_right (ss : l₂ ⊆ l) (d : Disjoint l₁ l) : Disjoint l₁ l₂
```

`List.disjoint_of_disjoint_cons_left` (theorem, [line 253](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L253))

```lean
theorem disjoint_of_disjoint_cons_left {l₁ l₂} : Disjoint (a :: l₁) l₂ → Disjoint l₁ l₂
```

`List.disjoint_of_disjoint_cons_right` (theorem, [line 256](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L256))

```lean
theorem disjoint_of_disjoint_cons_right {l₁ l₂} : Disjoint l₁ (a :: l₂) → Disjoint l₁ l₂
```

`List.disjoint_nil_left` (theorem, [line 259](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L259))

```lean
theorem disjoint_nil_left (l : List α) : Disjoint [] l
```

`List.disjoint_nil_right` (theorem, [line 261](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L261))

```lean
theorem disjoint_nil_right (l : List α) : Disjoint l []
```

`List.singleton_disjoint` (theorem, [line 264](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L264))

```lean
theorem singleton_disjoint : Disjoint [a] l ↔ a ∉ l
```

`List.disjoint_singleton` (theorem, [line 266](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L266))

```lean
theorem disjoint_singleton : Disjoint l [a] ↔ a ∉ l
```

`List.disjoint_append_left` (theorem, [line 269](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L269))

```lean
theorem disjoint_append_left : Disjoint (l₁ ++ l₂) l ↔ Disjoint l₁ l ∧ Disjoint l₂ l
```

`List.disjoint_append_right` (theorem, [line 272](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L272))

```lean
theorem disjoint_append_right : Disjoint l (l₁ ++ l₂) ↔ Disjoint l l₁ ∧ Disjoint l l₂
```

`List.disjoint_cons_left` (theorem, [line 275](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L275))

```lean
theorem disjoint_cons_left : Disjoint (a::l₁) l₂ ↔ (a ∉ l₂) ∧ Disjoint l₁ l₂
```

`List.disjoint_cons_right` (theorem, [line 278](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L278))

```lean
theorem disjoint_cons_right : Disjoint l₁ (a :: l₂) ↔ (a ∉ l₁) ∧ Disjoint l₁ l₂
```

`List.disjoint_of_disjoint_append_left_left` (theorem, [line 281](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L281))

```lean
theorem disjoint_of_disjoint_append_left_left (d : Disjoint (l₁ ++ l₂) l) : Disjoint l₁ l
```

`List.disjoint_of_disjoint_append_left_right` (theorem, [line 284](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L284))

```lean
theorem disjoint_of_disjoint_append_left_right (d : Disjoint (l₁ ++ l₂) l) : Disjoint l₂ l
```

`List.disjoint_of_disjoint_append_right_left` (theorem, [line 287](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L287))

```lean
theorem disjoint_of_disjoint_append_right_left (d : Disjoint l (l₁ ++ l₂)) : Disjoint l l₁
```

`List.disjoint_of_disjoint_append_right_right` (theorem, [line 290](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L290))

```lean
theorem disjoint_of_disjoint_append_right_right (d : Disjoint l (l₁ ++ l₂)) : Disjoint l l₂
```

> ## union

`List.union_def` (theorem, [line 299](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L299))

```lean
theorem union_def (l₁ l₂ : List α)  : l₁ ∪ l₂ = foldr .insert l₂ l₁
```

`List.nil_union` (theorem, [line 301](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L301))

```lean
theorem nil_union (l : List α) : nil ∪ l = l
```

`List.cons_union` (theorem, [line 303](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L303))

```lean
theorem cons_union (a : α) (l₁ l₂ : List α) :
    (a :: l₁) ∪ l₂ = (l₁ ∪ l₂).insert a
```

`List.mem_union_iff` (theorem, [line 306](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L306))

```lean
theorem mem_union_iff [LawfulBEq α] {x : α} {l₁ l₂ : List α} :
    x ∈ l₁ ∪ l₂ ↔ x ∈ l₁ ∨ x ∈ l₂
```

> ## inter

`List.inter_def` (theorem, [line 313](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L313))

```lean
theorem inter_def [BEq α] (l₁ l₂ : List α)  : l₁ ∩ l₂ = filter (elem · l₂) l₁
```

`List.mem_inter_iff` (theorem, [line 315](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L315))

```lean
theorem mem_inter_iff [BEq α] [LawfulBEq α] {x : α} {l₁ l₂ : List α} :
    x ∈ l₁ ∩ l₂ ↔ x ∈ l₁ ∧ x ∈ l₂
```

> ## product

`List.pair_mem_product` (theorem, [line 323](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L323))

> List.prod satisfies a specification of cartesian product on lists.

```lean
theorem pair_mem_product {xs : List α} {ys : List β} {x : α} {y : β} :
    (x, y) ∈ product xs ys ↔ x ∈ xs ∧ y ∈ ys
```

> ## monadic operations

`List.forIn_eq_bindList` (theorem, [line 330](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L330))

```lean
theorem forIn_eq_bindList [Monad m] [LawfulMonad m]
    (f : α → β → m (ForInStep β)) (l : List α) (init : β) :
    forIn l init f = ForInStep.run <$> (ForInStep.yield init).bindList f l
```

`List.mapM_eq_ok_iff_forall₂` (theorem, [line 336](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L336))

```lean
theorem mapM_eq_ok_iff_forall₂ {f : α → Except ε β} {l : List α} {bs : List β} :
    l.mapM f = .ok bs ↔ Forall₂ (fun a b => f a = .ok b) l bs
```

`List.exists_mapM_eq_ok_iff` (theorem, [line 340](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L340))

```lean
theorem exists_mapM_eq_ok_iff {f : α → Except ε β} {l : List α} :
    (∃ bs, l.mapM f = .ok bs) ↔ ∀ a ∈ l, ∃ b, f a = .ok b
```

`List.mapM_eq_error_iff` (theorem, [line 346](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L346))

> `mapM f` fails with `e` iff some element `a` fails with `e` and every element before it
> succeeds; `a` is the first failing element, since `mapM` stops at the first error.

```lean
theorem mapM_eq_error_iff {f : α → Except ε β} {l : List α} {e : ε} :
    l.mapM f = .error e ↔
      ∃ l₁ a l₂, l = l₁ ++ a :: l₂ ∧ (∀ x ∈ l₁, ∃ b, f x = .ok b) ∧ f a = .error e
```

`List.mapM_eq_some_iff_forall₂` (theorem, [line 357](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L357))

```lean
theorem mapM_eq_some_iff_forall₂ {f : α → Option β} {l : List α} {bs : List β} :
    l.mapM f = some bs ↔ Forall₂ (fun a b => f a = some b) l bs
```

`List.exists_mapM_eq_some_iff` (theorem, [line 361](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L361))

```lean
theorem exists_mapM_eq_some_iff {f : α → Option β} {l : List α} :
    (∃ bs, l.mapM f = some bs) ↔ ∀ a ∈ l, ∃ b, f a = some b
```

`List.isSome_mapM` (theorem, [line 365](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L365))

```lean
theorem isSome_mapM {f : α → Option β} {l : List α} :
    (l.mapM f).isSome ↔ ∀ a ∈ l, (f a).isSome
```

`List.mapM_eq_none_iff` (theorem, [line 369](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L369))

```lean
theorem mapM_eq_none_iff {f : α → Option β} {l : List α} :
    l.mapM f = none ↔ ∃ a ∈ l, f a = none
```

`List.allSome_eq_some_iff_forall₂` (theorem, [line 373](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L373))

```lean
theorem allSome_eq_some_iff_forall₂ {l : List (Option α)} {as : List α} :
    l.allSome = some as ↔ Forall₂ (fun o a => o = some a) l as
```

`List.exists_allSome_eq_some_iff` (theorem, [line 377](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L377))

```lean
theorem exists_allSome_eq_some_iff {l : List (Option α)} :
    (∃ as, l.allSome = some as) ↔ ∀ o ∈ l, ∃ a, o = some a
```

`List.isSome_allSome` (theorem, [line 381](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L381))

```lean
theorem isSome_allSome {l : List (Option α)} : l.allSome.isSome ↔ ∀ o ∈ l, o.isSome
```

`List.allSome_eq_none_iff` (theorem, [line 384](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L384))

```lean
theorem allSome_eq_none_iff {l : List (Option α)} : l.allSome = none ↔ none ∈ l
```

> ## diff

`List.diff_nil` (theorem, [line 392](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L392))

```lean
theorem diff_nil (l : List α) : l.diff [] = l
```

`List.diff_cons` (theorem, [line 396](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L396))

```lean
theorem diff_cons (l₁ l₂ : List α) (a : α) : l₁.diff (a :: l₂) = (l₁.erase a).diff l₂
```

`List.diff_cons_right` (theorem, [line 399](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L399))

```lean
theorem diff_cons_right (l₁ l₂ : List α) (a : α) : l₁.diff (a :: l₂) = (l₁.diff l₂).erase a
```

`List.diff_erase` (theorem, [line 402](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L402))

```lean
theorem diff_erase (l₁ l₂ : List α) (a : α) : (l₁.diff l₂).erase a = (l₁.erase a).diff l₂
```

`List.nil_diff` (theorem, [line 405](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L405))

```lean
theorem nil_diff (l : List α) : [].diff l = []
```

`List.cons_diff` (theorem, [line 408](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L408))

```lean
theorem cons_diff (a : α) (l₁ l₂ : List α) :
    (a :: l₁).diff l₂ = if a ∈ l₂ then l₁.diff (l₂.erase a) else a :: l₁.diff l₂
```

`List.cons_diff_of_mem` (theorem, [line 419](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L419))

```lean
theorem cons_diff_of_mem {a : α} {l₂ : List α} (h : a ∈ l₂) (l₁ : List α) :
    (a :: l₁).diff l₂ = l₁.diff (l₂.erase a)
```

`List.cons_diff_of_not_mem` (theorem, [line 422](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L422))

```lean
theorem cons_diff_of_not_mem {a : α} {l₂ : List α} (h : a ∉ l₂) (l₁ : List α) :
    (a :: l₁).diff l₂ = a :: l₁.diff l₂
```

`List.diff_eq_foldl` (theorem, [line 425](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L425))

```lean
theorem diff_eq_foldl : ∀ l₁ l₂ : List α, l₁.diff l₂ = foldl List.erase l₁ l₂
```

`List.diff_append` (theorem, [line 429](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L429))

```lean
theorem diff_append (l₁ l₂ l₃ : List α) : l₁.diff (l₂ ++ l₃) = (l₁.diff l₂).diff l₃
```

`List.diff_sublist` (theorem, [line 432](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L432))

```lean
theorem diff_sublist : ∀ l₁ l₂ : List α, l₁.diff l₂ <+ l₁
  | _, [] => .refl _
  | l₁, a :: l₂ =>
    calc
      l₁.diff (a :: l₂) = (l₁.erase a).diff l₂
```

`List.diff_subset` (theorem, [line 440](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L440))

```lean
theorem diff_subset (l₁ l₂ : List α) : l₁.diff l₂ ⊆ l₁
```

`List.mem_diff_of_mem` (theorem, [line 442](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L442))

```lean
theorem mem_diff_of_mem {a : α} : ∀ {l₁ l₂ : List α}, a ∈ l₁ → a ∉ l₂ → a ∈ l₁.diff l₂
```

`List.Sublist.diff_right` (theorem, [line 448](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L448))

```lean
theorem Sublist.diff_right : ∀ {l₁ l₂ l₃ : List α}, l₁ <+ l₂ → l₁.diff l₃ <+ l₂.diff l₃
```

`List.Sublist.erase_diff_erase_sublist` (theorem, [line 452](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L452))

```lean
theorem Sublist.erase_diff_erase_sublist {a : α} :
    ∀ {l₁ l₂ : List α}, l₁ <+ l₂ → (l₂.erase a).diff (l₁.erase a) <+ l₂.diff l₁
```

> ## drop

`List.disjoint_take_drop` (theorem, [line 466](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L466))

```lean
theorem disjoint_take_drop : ∀ {l : List α}, l.Nodup → m ≤ n → Disjoint (l.take m) (l.drop n)
```

> ## Pairwise

`List.pairwise_cons_cons` (theorem, [line 480](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L480))

```lean
theorem pairwise_cons_cons :
    Pairwise R (a :: b :: l) ↔ R a b ∧ Pairwise R (a :: l) ∧ Pairwise R (b :: l)
```

`List.Pairwise.isChain` (theorem, [line 484](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L484))

```lean
protected theorem Pairwise.isChain (p : Pairwise R l) : IsChain R l
```

> ## IsChain

`List.rel_of_isChain_cons_cons` (theorem, [line 489](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L489))

```lean
theorem rel_of_isChain_cons_cons (p : IsChain R (a :: b :: l)) : R a b
```

`List.IsChain.rel` (alias, [line 492](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L492))

```lean
alias IsChain.rel
```

`List.isChain_of_isChain_cons` (theorem, [line 494](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L494))

```lean
theorem isChain_of_isChain_cons (p : IsChain R (b :: l)) : IsChain R l
```

`List.IsChain.of_cons` (alias, [line 496](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L496))

```lean
alias IsChain.of_cons
```

`List.isChain_cons_of_isChain_cons_cons` (theorem, [line 499](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L499))

```lean
theorem isChain_cons_of_isChain_cons_cons : IsChain R (a :: b :: l) →
    IsChain R (b :: l)
```

`List.isChain_of_isChain_cons_cons` (theorem, [line 503](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L503))

```lean
theorem isChain_of_isChain_cons_cons : IsChain R (a :: b :: l) →
    IsChain R l
```

`List.IsChain.imp` (theorem, [line 507](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L507))

```lean
theorem IsChain.imp (H : ∀ ⦃a b : α⦄, R a b → S a b)
    (p : IsChain R l) : IsChain S l
```

`List.IsChain.cons_of_imp` (theorem, [line 510](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L510))

```lean
theorem IsChain.cons_of_imp (h : ∀ c, R a c → R b c) :
    IsChain R (a :: l) → IsChain R (b :: l)
```

`List.IsChain.cons_of_imp_of_cons` (alias, [line 514](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L514))

```lean
alias IsChain.cons_of_imp_of_cons
```

`List.IsChain.cons_of_imp_of_imp` (theorem, [line 516](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L516))

```lean
theorem IsChain.cons_of_imp_of_imp (HRS : ∀ ⦃a b : α⦄, R a b → S a b)
    (Hab : ∀ ⦃c⦄, R a c → S b c) (h : IsChain R (a :: l)) : IsChain S (b :: l)
```

`List.isChain_iff_pairwise` (theorem, [line 520](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L520))

```lean
theorem isChain_iff_pairwise [Trans R R R] : IsChain R l ↔ Pairwise R l
```

`List.IsChain.pairwise` (theorem, [line 526](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L526))

```lean
protected theorem IsChain.pairwise [Trans R R R] (c : IsChain R l) :
    Pairwise R l
```

`List.isChain_iff_getElem` (theorem, [line 529](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L529))

```lean
theorem isChain_iff_getElem {l : List α} :
    IsChain R l ↔ ∀ (i : Nat) (_hi : i + 1 < l.length), R l[i] l[i + 1]
```

`List.IsChain.getElem` (theorem, [line 534](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L534))

```lean
theorem IsChain.getElem {l : List α} (c : IsChain R l) (i : Nat) (hi : i + 1 < l.length) :
    R l[i] l[i + 1]
```

> ## range', range

`List.isChain_range'` (theorem, [line 539](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L539))

```lean
theorem isChain_range' (s : Nat) : ∀ n step : Nat,
    IsChain (fun a b => b = a + step) (range' s n step)
```

`List.isChain_lt_range'` (theorem, [line 545](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L545))

```lean
theorem isChain_lt_range' (s n : Nat) (h : 0 < step) :
    IsChain (· < ·) (range' s n step)
```

`List.filterMap_range_getElem?` (theorem, [line 549](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L549))

```lean
theorem filterMap_range_getElem? {xs : List α} :
    (range xs.length).filterMap (xs[·]?) = xs
```

> ## foldrIdx

`List.foldrIdx_nil` (theorem, [line 559](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L559))

```lean
theorem foldrIdx_nil : ([] : List α).foldrIdx f i s = i
```

`List.foldrIdx_cons` (theorem, [line 561](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L561))

```lean
theorem foldrIdx_cons :
    (x :: xs : List α).foldrIdx f i s = f s x (foldrIdx f i xs (s + 1))
```

`List.foldrIdx_start` (theorem, [line 564](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L564))

```lean
theorem foldrIdx_start :
    (xs : List α).foldrIdx f i s = (xs : List α).foldrIdx (f <| · + s) i
```

`List.foldrIdx_const` (theorem, [line 568](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L568))

```lean
theorem foldrIdx_const : (xs : List α).foldrIdx (Function.const Nat f) i s = xs.foldr f i
```

`List.foldrIdx_eq_foldr_zipIdx` (theorem, [line 571](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L571))

```lean
theorem foldrIdx_eq_foldr_zipIdx : (xs : List α).foldrIdx f i s =
    (xs.zipIdx s).foldr (fun ab => f ab.2 ab.1) i
```

> ## foldlIdx

`List.foldlIdx_nil` (theorem, [line 577](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L577))

```lean
theorem foldlIdx_nil : ([] : List α).foldlIdx f i s = i
```

`List.foldlIdx_cons` (theorem, [line 579](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L579))

```lean
theorem foldlIdx_cons :
    (x :: xs : List α).foldlIdx f i s = foldlIdx f (f s i x) xs (s + 1)
```

`List.foldlIdx_start` (theorem, [line 582](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L582))

```lean
theorem foldlIdx_start :
    (xs : List α).foldlIdx f i s = (xs : List α).foldlIdx (f <| · + s) i
```

`List.foldlIdx_const` (theorem, [line 586](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L586))

```lean
theorem foldlIdx_const : (xs : List α).foldlIdx (Function.const Nat f) i s = xs.foldl f i
```

`List.foldlIdx_eq_foldl_zipIdx` (theorem, [line 589](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L589))

```lean
theorem foldlIdx_eq_foldl_zipIdx : (xs : List α).foldlIdx f i s =
    (xs.zipIdx s).foldl (fun b ab => f ab.2 b ab.1) i
```

> ## findIdxs

`List.findIdxs_nil` (theorem, [line 595](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L595))

```lean
theorem findIdxs_nil : ([] : List α).findIdxs p s = []
```

`List.findIdxs_cons` (theorem, [line 597](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L597))

```lean
theorem findIdxs_cons :
    (x :: xs : List α).findIdxs p s =
    if p x then s :: xs.findIdxs p (s + 1) else xs.findIdxs p (s + 1)
```

`List.findIdxs_singleton` (theorem, [line 602](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L602))

```lean
theorem findIdxs_singleton :
    [x].findIdxs p s = if p x then [s] else []
```

`List.findIdxs_start` (theorem, [line 605](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L605))

```lean
theorem findIdxs_start :
    (xs : List α).findIdxs p s = (xs.findIdxs p).map (· + s)
```

`List.findIdxs_eq_filterMap_zipIdx` (theorem, [line 609](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L609))

```lean
theorem findIdxs_eq_filterMap_zipIdx : (xs : List α).findIdxs p s =
    ((xs.zipIdx s).filterMap fun ab => bif p ab.1 then ab.2 else none)
```

`List.mem_findIdxs_iff_getElem_sub_pos` (theorem, [line 614](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L614))

```lean
theorem mem_findIdxs_iff_getElem_sub_pos :
    i ∈ (xs : List α).findIdxs p s ↔ s ≤ i ∧
    ∃ (hix : i - s < xs.length), p xs[i - s]
```

`List.mem_findIdxs_iff_exists_getElem_pos` (theorem, [line 619](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L619))

```lean
theorem mem_findIdxs_iff_exists_getElem_pos :
    i ∈ (xs : List α).findIdxs p ↔ ∃ (hix : i < xs.length), p xs[i]
```

`List.mem_findIdxs_iff_pos_getElem` (theorem, [line 622](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L622))

```lean
theorem mem_findIdxs_iff_pos_getElem (hi : i < (xs : List α).length) :
    i ∈ xs.findIdxs p ↔ p xs[i]
```

`List.ge_of_mem_findIdxs` (theorem, [line 625](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L625))

```lean
theorem ge_of_mem_findIdxs : ∀ y ∈ (xs : List α).findIdxs p s, s ≤ y
```

`List.lt_add_of_mem_findIdxs` (theorem, [line 627](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L627))

```lean
theorem lt_add_of_mem_findIdxs :
    ∀ y ∈ (xs : List α).findIdxs p s, y < xs.length + s
```

`List.findIdxs_eq_nil_iff` (theorem, [line 630](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L630))

```lean
theorem findIdxs_eq_nil_iff :
    (xs : List α).findIdxs p s = [] ↔ ∀ x ∈ xs, p x = false
```

`List.length_findIdxs` (theorem, [line 634](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L634))

```lean
theorem length_findIdxs : ((xs : List α).findIdxs p s).length = xs.countP p
```

`List.pairwise_findIdxs` (theorem, [line 638](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L638))

```lean
theorem pairwise_findIdxs : ((xs : List α).findIdxs p s).Pairwise (· < ·)
```

`List.isChain_findIdxs` (theorem, [line 642](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L642))

```lean
theorem isChain_findIdxs : ((xs : List α).findIdxs p s).IsChain (· < ·)
```

`List.nodup_findIdxs` (theorem, [line 646](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L646))

```lean
theorem nodup_findIdxs : ((xs : List α).findIdxs p s).Nodup
```

`List.findIdxs_map` (theorem, [line 649](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L649))

```lean
theorem findIdxs_map :
    ((xs : List α).map f).findIdxs p s = xs.findIdxs (p ∘ f) s
```

`List.findIdxs_append` (theorem, [line 654](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L654))

```lean
theorem findIdxs_append :
    ((xs : List α) ++ ys).findIdxs p s = xs.findIdxs p s ++ ys.findIdxs p (s + xs.length)
```

`List.findIdxs_take` (theorem, [line 659](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L659))

```lean
theorem findIdxs_take :
    ((xs : List α).take n).findIdxs p s = (xs.findIdxs p s).take ((xs.take n).countP p)
```

`List.le_getElem_findIdxs` (theorem, [line 664](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L664))

```lean
theorem le_getElem_findIdxs (h : i < ((xs : List α).findIdxs p s).length) :
    s ≤ (xs.findIdxs p s)[i]
```

`List.getElem_findIdxs_lt` (theorem, [line 670](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L670))

```lean
theorem getElem_findIdxs_lt (h : i < ((xs : List α).findIdxs p s).length) :
    (xs.findIdxs p s)[i] < xs.length + s
```

`List.getElem_filter_eq_getElem_getElem_findIdxs_sub` (theorem, [line 675](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L675))

```lean
theorem getElem_filter_eq_getElem_getElem_findIdxs_sub (s : Nat)
    (h : i < ((xs : List α).filter p).length) :
    (xs.filter p)[i] = xs[(xs.findIdxs p s)[i]'(by grind) - s]'(by grind)
```

`List.getElem_filter_eq_getElem_getElem_findIdxs` (theorem, [line 680](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L680))

```lean
theorem getElem_filter_eq_getElem_getElem_findIdxs
    (h : i < ((xs : List α).filter p).length) :
    (xs.filter p)[i] = xs[(xs.findIdxs p)[i]'(by grind)]'(by grind)
```

`List.getElem_getElem_findIdxs_sub` (theorem, [line 687](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L687))

```lean
theorem getElem_getElem_findIdxs_sub (s : Nat)
    (h : i < ((xs : List α).findIdxs p s).length) :
    haveI : (findIdxs p xs s)[i] - s < xs.length := by grind
    p xs[(xs.findIdxs p s)[i] - s]
```

`List.getElem_getElem_findIdxs` (theorem, [line 693](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L693))

```lean
theorem getElem_getElem_findIdxs
    (h : i < ((xs : List α).findIdxs p).length) :
    haveI : (findIdxs p xs)[i] < xs.length := by grind
    p xs[(xs.findIdxs p)[i]]
```

`List.getElem_zero_findIdxs_eq_findIdx_add` (theorem, [line 699](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L699))

```lean
theorem getElem_zero_findIdxs_eq_findIdx_add (h : 0 < ((xs : List α).findIdxs p s).length) :
    (xs.findIdxs p s)[0] = xs.findIdx p + s
```

`List.getElem_zero_findIdxs_eq_findIdx` (theorem, [line 703](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L703))

```lean
theorem getElem_zero_findIdxs_eq_findIdx (h : 0 < ((xs : List α).findIdxs p).length) :
    (xs.findIdxs p)[0] = xs.findIdx p
```

`List.findIdx_add_mem_findIdxs` (theorem, [line 706](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L706))

```lean
theorem findIdx_add_mem_findIdxs (s : Nat)
    (h : (xs : List α).findIdx p < xs.length) : xs.findIdx p + s ∈ xs.findIdxs p s
```

`List.findIdx_mem_findIdxs` (theorem, [line 710](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L710))

```lean
theorem findIdx_mem_findIdxs (h : (xs : List α).findIdx p < xs.length) :
    xs.findIdx p ∈ xs.findIdxs p
```

> ## findIdxsValues

`List.findIdxsValues_eq_zip_filter_findIdxs` (theorem, [line 716](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L716))

```lean
theorem findIdxsValues_eq_zip_filter_findIdxs :
    (xs : List α).findIdxsValues p s = (xs.findIdxs p s).zip (xs.filter p)
```

`List.unzip_findIdxsValues` (theorem, [line 721](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L721))

```lean
theorem unzip_findIdxsValues :
    ((xs : List α).findIdxsValues p s).unzip = (xs.findIdxs p s, xs.filter p)
```

> ## findIdxNth

`List.findIdxNth_nil` (theorem, [line 727](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L727))

```lean
theorem findIdxNth_nil : ([] : List α).findIdxNth p n = 0
```

`List.findIdxNth_cons` (theorem, [line 730](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L730))

```lean
theorem findIdxNth_cons {a : α} :
    (a :: xs).findIdxNth p n =
    if n = 0 then if p a then 0 else xs.findIdxNth p 0 + 1
    else if p a then xs.findIdxNth p (n - 1) + 1
    else xs.findIdxNth p n + 1
```

`List.findIdxNth_cons_zero` (theorem, [line 739](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L739))

```lean
theorem findIdxNth_cons_zero {a : α} :
    (a :: xs).findIdxNth p 0 = if p a then 0 else xs.findIdxNth p 0 + 1
```

`List.findIdxNth_cons_succ` (theorem, [line 742](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L742))

```lean
theorem findIdxNth_cons_succ {a : α} :
    (a :: xs).findIdxNth p (n + 1) =
    if p a then xs.findIdxNth p n + 1 else xs.findIdxNth p (n + 1) + 1
```

`List.findIdxNth_cons_of_neg` (theorem, [line 746](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L746))

```lean
theorem findIdxNth_cons_of_neg {a : α} (h : p a = false) :
    (a :: xs).findIdxNth p n = xs.findIdxNth p n + 1
```

`List.findIdxNth_cons_of_pos` (theorem, [line 749](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L749))

```lean
theorem findIdxNth_cons_of_pos {a : α} (h : p a) :
    (a :: xs).findIdxNth p n = if n = 0 then 0 else
    xs.findIdxNth p (n - 1) + 1
```

`List.findIdxNth_cons_zero_of_pos` (theorem, [line 753](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L753))

```lean
theorem findIdxNth_cons_zero_of_pos {a : α} (h : p a) :
    (a :: xs).findIdxNth p 0 = 0
```

`List.findIdxNth_cons_succ_of_pos` (theorem, [line 756](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L756))

```lean
theorem findIdxNth_cons_succ_of_pos {a : α} (h : p a) :
    (a :: xs).findIdxNth p (n + 1) = xs.findIdxNth p n + 1
```

`List.getElem_findIdxs_eq_findIdxNth_add` (theorem, [line 759](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L759))

```lean
theorem getElem_findIdxs_eq_findIdxNth_add {xs : List α} {h : n < (xs.findIdxs p s).length} :
    (xs.findIdxs p s)[n] = xs.findIdxNth p n + s
```

`List.getElem_findIdxs_eq_findIdxNth` (theorem, [line 764](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L764))

```lean
theorem getElem_findIdxs_eq_findIdxNth {xs : List α} {h : n < (xs.findIdxs p).length} :
    (xs.findIdxs p)[n] = xs.findIdxNth p n
```

`List.pos_findIdxNth_getElem` (theorem, [line 767](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L767))

```lean
theorem pos_findIdxNth_getElem {xs : List α} {h : xs.findIdxNth p n < xs.length} :
    p xs[xs.findIdxNth p n]
```

`List.findIdxNth_zero` (theorem, [line 772](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L772))

```lean
theorem findIdxNth_zero : (xs : List α).findIdxNth p 0 = xs.findIdx p
```

`List.findIdxNth_lt_length_iff` (theorem, [line 776](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L776))

```lean
theorem findIdxNth_lt_length_iff {xs : List α} :
    xs.findIdxNth p n < xs.length ↔ n < xs.countP p
```

`List.findIdxNth_eq_length_iff` (theorem, [line 781](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L781))

```lean
theorem findIdxNth_eq_length_iff {xs : List α} :
    xs.findIdxNth p n = xs.length ↔ xs.countP p ≤ n
```

`List.findIdxNth_le_length` (theorem, [line 786](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L786))

```lean
theorem findIdxNth_le_length {xs : List α} :
    xs.findIdxNth p n ≤ xs.length
```

`List.findIdxNth_lt_length_of_lt_countP` (theorem, [line 789](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L789))

```lean
theorem findIdxNth_lt_length_of_lt_countP {xs : List α} (h : n < xs.countP p) :
    xs.findIdxNth p n < xs.length
```

`List.findIdxNth_eq_length_of_ge_countP` (theorem, [line 792](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L792))

```lean
theorem findIdxNth_eq_length_of_ge_countP {xs : List α} :
    xs.countP p ≤ n → xs.findIdxNth p n = xs.length
```

`List.findIdxNth_le_findIdxNth_iff` (theorem, [line 795](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L795))

```lean
theorem findIdxNth_le_findIdxNth_iff {xs : List α} :
    xs.findIdxNth p n ≤ xs.findIdxNth p m ↔ countP p xs ≤ m ∨ n ≤ m
```

`List.findIdxNth_lt_findIdxNth_iff` (theorem, [line 801](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L801))

```lean
theorem findIdxNth_lt_findIdxNth_iff {xs : List α} :
    xs.findIdxNth p n < xs.findIdxNth p m ↔ n < xs.countP p ∧ n < m
```

`List.findIdxNth_eq_findIdxNth_iff` (theorem, [line 805](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L805))

```lean
theorem findIdxNth_eq_findIdxNth_iff {xs : List α} :
    xs.findIdxNth p n = xs.findIdxNth p m ↔
    (xs.countP p ≤ m ∨ n ≤ m) ∧ (xs.countP p ≤ n ∨ m ≤ n)
```

`List.findIdxNth_lt_findIdxNth_iff_of_lt_countP` (theorem, [line 810](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L810))

```lean
theorem findIdxNth_lt_findIdxNth_iff_of_lt_countP {xs : List α} (hn : n < xs.countP p) :
    xs.findIdxNth p n < xs.findIdxNth p m ↔ n < m
```

`List.findIdxNth_mono` (theorem, [line 814](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L814))

```lean
theorem findIdxNth_mono {xs : List α} (hnm : n ≤ m):
    xs.findIdxNth p n ≤ xs.findIdxNth p m
```

`List.findIdxNth_eq_findIdxNth_iff_of_left_lt_countP` (theorem, [line 818](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L818))

```lean
theorem findIdxNth_eq_findIdxNth_iff_of_left_lt_countP {xs : List α} (hn : n < xs.countP p) :
    xs.findIdxNth p n = xs.findIdxNth p m ↔ n = m
```

`List.findIdxNth_eq_findIdxNth_iff_of_right_lt_countP` (theorem, [line 822](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L822))

```lean
theorem findIdxNth_eq_findIdxNth_iff_of_right_lt_countP {xs : List α} (hm : m < xs.countP p) :
    xs.findIdxNth p n = xs.findIdxNth p m ↔ n = m
```

`List.findIdxNth_eq_findIdxNth_of_ge_countP_ge_countP` (theorem, [line 826](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L826))

```lean
theorem findIdxNth_eq_findIdxNth_of_ge_countP_ge_countP {xs : List α} (hn : xs.countP p ≤ n)
    (hm : xs.countP p ≤ m) : xs.findIdxNth p n = xs.findIdxNth p m
```

> ## idxOf

`List.eraseIdx_idxOf_eq_erase` (theorem, [line 832](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L832))

```lean
theorem eraseIdx_idxOf_eq_erase [BEq α] (a : α) (l : List α) :
    l.eraseIdx (l.idxOf a) = l.erase a
```

`List.idxOf_eq_getD_idxOf?` (theorem, [line 836](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L836))

```lean
theorem idxOf_eq_getD_idxOf? [BEq α] (a : α) (l : List α) :
    l.idxOf a = (l.idxOf? a).getD l.length
```

> ## idxsOf

`List.idxsOf_nil` (theorem, [line 842](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L842))

```lean
theorem idxsOf_nil [BEq α] : ([] : List α).idxsOf x s = []
```

`List.idxsOf_cons` (theorem, [line 844](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L844))

```lean
theorem idxsOf_cons [BEq α] : (x :: xs : List α).idxsOf y s =
    if x == y then s :: xs.idxsOf y (s + 1) else xs.idxsOf y (s + 1)
```

`List.idxsOf_start` (theorem, [line 847](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L847))

```lean
theorem idxsOf_start [BEq α] :
    (xs : List α).idxsOf x s = (xs.idxsOf x).map (· + s)
```

`List.idxsOf_eq_filterMap_zipIdx` (theorem, [line 850](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L850))

```lean
theorem idxsOf_eq_filterMap_zipIdx [BEq α] : (xs : List α).idxsOf x s =
    ((xs.zipIdx s).filterMap fun ab => bif ab.1 == x then ab.2 else none)
```

`List.mem_idxsOf_iff_getElem_sub_pos` (theorem, [line 855](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L855))

```lean
theorem mem_idxsOf_iff_getElem_sub_pos [BEq α] :
    i ∈ (xs : List α).idxsOf x s ↔ s ≤ i ∧
    ∃ (hix : i - s < xs.length), xs[i - s] == x
```

`List.mem_idxsOf_iff_exists_getElem_pos` (theorem, [line 859](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L859))

```lean
theorem mem_idxsOf_iff_exists_getElem_pos [BEq α] :
    i ∈ (xs : List α).idxsOf x ↔ ∃ (hix : i < xs.length), xs[i] == x
```

`List.mem_idxsOf_iff_getElem_pos` (theorem, [line 862](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L862))

```lean
theorem mem_idxsOf_iff_getElem_pos [BEq α] (hi : i < (xs : List α).length) :
    i ∈ xs.idxsOf x ↔ xs[i] == x
```

`List.ge_of_mem_idxsOf` (theorem, [line 865](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L865))

```lean
theorem ge_of_mem_idxsOf [BEq α] : ∀ y ∈ (xs : List α).idxsOf x s, s ≤ y
```

`List.lt_add_of_mem_idxsOf` (theorem, [line 867](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L867))

```lean
theorem lt_add_of_mem_idxsOf [BEq α] :
    ∀ y ∈ (xs : List α).idxsOf x s, y < xs.length + s
```

`List.idxsOf_eq_nil_iff` (theorem, [line 870](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L870))

```lean
theorem idxsOf_eq_nil_iff [BEq α] :
    (xs : List α).idxsOf x s = [] ↔ ∀ y ∈ xs, (y == x) = false
```

`List.length_idxsOf` (theorem, [line 873](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L873))

```lean
theorem length_idxsOf [BEq α] :
    ((xs : List α).idxsOf x s).length = xs.count x
```

`List.pairwise_idxsOf` (theorem, [line 877](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L877))

```lean
theorem pairwise_idxsOf [BEq α] : ((xs : List α).idxsOf x s).Pairwise (· < ·)
```

`List.isChain_idxsOf` (theorem, [line 881](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L881))

```lean
theorem isChain_idxsOf [BEq α] : ((xs : List α).idxsOf x s).IsChain (· < ·)
```

`List.nodup_idxsOf` (theorem, [line 885](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L885))

```lean
theorem nodup_idxsOf [BEq α] : ((xs : List α).idxsOf x s).Nodup
```

`List.idxsOf_map` (theorem, [line 889](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L889))

```lean
theorem idxsOf_map [BEq α] {f : β → α} :
    ((xs : List β).map f).idxsOf x s = xs.findIdxs (f · == x) s
```

`List.idxsOf_append` (theorem, [line 893](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L893))

```lean
theorem idxsOf_append [BEq α] :
    ((xs : List α) ++ ys).idxsOf x s = xs.idxsOf x s ++ ys.idxsOf x (s + xs.length)
```

`List.idxsOf_take` (theorem, [line 898](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L898))

```lean
theorem idxsOf_take [BEq α] :
    ((xs : List α).take n).idxsOf x s = (xs.idxsOf x s).take ((xs.take n).count x)
```

`List.le_getElem_idxsOf` (theorem, [line 903](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L903))

```lean
theorem le_getElem_idxsOf [BEq α] (h : i < ((xs : List α).idxsOf x s).length) :
    s ≤ (xs.idxsOf x s)[i]
```

`List.getElem_idxsOf_lt` (theorem, [line 907](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L907))

```lean
theorem getElem_idxsOf_lt [BEq α] (h : i < ((xs : List α).idxsOf x s).length) :
    (xs.idxsOf x s)[i] < xs.length + s
```

`List.getElem_getElem_idxsOf_sub` (theorem, [line 912](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L912))

```lean
theorem getElem_getElem_idxsOf_sub [BEq α] (s : Nat)
    (h : i < ((xs : List α).idxsOf x s).length) :
    haveI : (idxsOf x xs s)[i] - s < xs.length := by grind
    xs[(xs.idxsOf x s)[i] - s] == x
```

`List.getElem_getElem_idxsOf_sub_of_lawful` (theorem, [line 920](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L920))

```lean
theorem getElem_getElem_idxsOf_sub_of_lawful [BEq α] [LawfulBEq α] (s : Nat)
    (h : i < ((xs : List α).idxsOf x s).length) :
    haveI : (idxsOf x xs s)[i] - s < xs.length := by grind
    xs[(xs.idxsOf x s)[i] - s] = x
```

`List.getElem_getElem_idxsOf` (theorem, [line 925](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L925))

```lean
theorem getElem_getElem_idxsOf [BEq α] (h : i < ((xs : List α).idxsOf x).length) :
    haveI : (idxsOf x xs)[i] < xs.length := by grind
    xs[(xs.idxsOf x)[i]] == x
```

`List.getElem_getElem_idxsOf_of_lawful` (theorem, [line 930](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L930))

```lean
theorem getElem_getElem_idxsOf_of_lawful [BEq α] [LawfulBEq α]
    (h : i < ((xs : List α).idxsOf x).length) :
    haveI : (idxsOf x xs)[i] < xs.length := by grind
  xs[(xs.idxsOf x)[i]] = x
```

`List.mem_idxsOf_getElem` (theorem, [line 935](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L935))

```lean
theorem mem_idxsOf_getElem [BEq α] [EquivBEq α] (h : i < (xs : List α).length) :
    i ∈ xs.idxsOf xs[i]
```

`List.getElem_zero_idxsOf_eq_idxOf_add` (theorem, [line 941](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L941))

```lean
theorem getElem_zero_idxsOf_eq_idxOf_add [BEq α] (h : 0 < ((xs : List α).idxsOf x s).length) :
    (xs.idxsOf x s)[0] = xs.idxOf x + s
```

`List.getElem_zero_idxsOf_eq_idxOf` (theorem, [line 945](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L945))

```lean
theorem getElem_zero_idxsOf_eq_idxOf [BEq α] (h : 0 < ((xs : List α).idxsOf x).length) :
    (xs.idxsOf x)[0] = xs.idxOf x
```

`List.idxOf_add_mem_idxsOf` (theorem, [line 948](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L948))

```lean
theorem idxOf_add_mem_idxsOf [BEq α] (s : Nat) (h : (xs : List α).idxOf x < xs.length) :
    xs.idxOf x + s ∈ xs.idxsOf x s
```

`List.idxOf_mem_idxsOf` (theorem, [line 953](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L953))

```lean
theorem idxOf_mem_idxsOf [BEq α] (h : (xs : List α).idxOf x < xs.length) :
    xs.idxOf x ∈ xs.idxsOf x
```

> ## idxOfNth

`List.idxOfNth_nil` (theorem, [line 958](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L958))

```lean
theorem idxOfNth_nil [BEq α] : ([] : List α).idxOfNth x n = 0
```

`List.idxOfNth_cons` (theorem, [line 961](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L961))

```lean
theorem idxOfNth_cons [BEq α] {a : α} :
    (a :: xs).idxOfNth x n =
    if n = 0 then if a == x then 0 else xs.idxOfNth x 0 + 1
    else if a == x then xs.idxOfNth x (n - 1) + 1
    else xs.idxOfNth x n + 1
```

`List.idxOfNth_cons_zero` (theorem, [line 967](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L967))

```lean
theorem idxOfNth_cons_zero [BEq α] {a : α} :
    (a :: xs).idxOfNth x 0 = if a == x then 0 else xs.idxOfNth x 0 + 1
```

`List.idxOfNth_cons_succ` (theorem, [line 970](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L970))

```lean
theorem idxOfNth_cons_succ [BEq α] {a : α} :
    (a :: xs).idxOfNth x (n + 1) =
    if a == x then xs.idxOfNth x n + 1
    else xs.idxOfNth x (n + 1) + 1
```

`List.idxOfNth_cons_of_not_beq` (theorem, [line 975](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L975))

```lean
theorem idxOfNth_cons_of_not_beq {a : α} [BEq α] (h : (a == x) = false) :
    (a :: xs).idxOfNth x n = xs.idxOfNth x n + 1
```

`List.idxOfNth_cons_of_beq` (theorem, [line 978](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L978))

```lean
theorem idxOfNth_cons_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).idxOfNth x n = if n = 0 then 0 else xs.idxOfNth x (n - 1) + 1
```

`List.idxOfNth_cons_zero_of_beq` (theorem, [line 981](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L981))

```lean
theorem idxOfNth_cons_zero_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).idxOfNth x 0 = 0
```

`List.idxOfNth_cons_succ_of_beq` (theorem, [line 984](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L984))

```lean
theorem idxOfNth_cons_succ_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).idxOfNth x (n + 1) = xs.idxOfNth x n + 1
```

`List.getElem_idxOf_eq_idxOfNth_add` (theorem, [line 987](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L987))

```lean
theorem getElem_idxOf_eq_idxOfNth_add {xs : List α} [BEq α] {h : n < (xs.idxsOf x s).length} :
    (xs.idxsOf x s)[n] = xs.idxOfNth x n + s
```

`List.getElem_idxOf_eq_idxOfNth` (theorem, [line 992](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L992))

```lean
theorem getElem_idxOf_eq_idxOfNth {xs : List α} [BEq α] {h : n < (xs.idxsOf x).length} :
    (xs.idxsOf x)[n] = xs.idxOfNth x n
```

`List.getElem_idxOfNth_beq` (theorem, [line 995](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L995))

```lean
theorem getElem_idxOfNth_beq {xs : List α} [BEq α] {h : xs.idxOfNth x n < xs.length} :
    xs[xs.idxOfNth x n] == x
```

`List.getElem_idxOfNth_eq` (theorem, [line 1001](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1001))

```lean
theorem getElem_idxOfNth_eq {xs : List α} [BEq α] [LawfulBEq α] {h : xs.idxOfNth x n < xs.length} :
    xs[xs.idxOfNth x n] = x
```

`List.idxOfNth_zero` (theorem, [line 1004](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1004))

```lean
theorem idxOfNth_zero [BEq α] : (xs : List α).idxOfNth x 0 = xs.idxOf x
```

`List.idxOfNth_lt_length_iff` (theorem, [line 1008](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1008))

```lean
theorem idxOfNth_lt_length_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n < xs.length ↔ n < xs.count x
```

`List.idxOfNth_eq_length_iff` (theorem, [line 1012](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1012))

```lean
theorem idxOfNth_eq_length_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n = xs.length ↔ xs.count x ≤ n
```

`List.idxOfNth_le_length` (theorem, [line 1015](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1015))

```lean
theorem idxOfNth_le_length [BEq α] {xs : List α} :
    xs.idxOfNth x n ≤ xs.length
```

`List.idxOfNth_lt_length_of_lt_count` (theorem, [line 1020](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1020))

```lean
theorem idxOfNth_lt_length_of_lt_count {xs : List α} [BEq α] :
    n < xs.count x → xs.idxOfNth x n < xs.length
```

`List.idxOfNth_eq_length_of_ge_count` (theorem, [line 1023](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1023))

```lean
theorem idxOfNth_eq_length_of_ge_count {xs : List α} [BEq α] :
    xs.count x ≤ n → xs.idxOfNth x n = xs.length
```

`List.idxOfNth_lt_idxOfNth_iff` (theorem, [line 1026](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1026))

```lean
theorem idxOfNth_lt_idxOfNth_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n < xs.idxOfNth x m ↔ n < xs.count x ∧ n < m
```

`List.idxOfNth_eq_idxOfNth_iff` (theorem, [line 1029](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1029))

```lean
theorem idxOfNth_eq_idxOfNth_iff [BEq α] {xs : List α} :
    xs.idxOfNth x n = xs.idxOfNth x m ↔
    (xs.count x ≤ m ∨ n ≤ m) ∧ (xs.count x ≤ n ∨ m ≤ n)
```

`List.idxOfNth_lt_idxOfNth_iff_of_lt_count` (theorem, [line 1033](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1033))

```lean
theorem idxOfNth_lt_idxOfNth_iff_of_lt_count [BEq α] {xs : List α} (hn : n < xs.count x) :
    xs.idxOfNth x n < xs.idxOfNth x m ↔ n < m
```

`List.idxOfNth_mono` (theorem, [line 1036](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1036))

```lean
theorem idxOfNth_mono [BEq α] {xs : List α} (hnm : n ≤ m):
    xs.idxOfNth x n ≤ xs.idxOfNth x m
```

`List.idxOfNth_eq_idxOfNth_iff_of_left_lt_count` (theorem, [line 1039](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1039))

```lean
theorem idxOfNth_eq_idxOfNth_iff_of_left_lt_count [BEq α] {xs : List α}
    (hn : n < xs.count x) : xs.idxOfNth x n = xs.idxOfNth x m ↔ n = m
```

`List.idxOfNth_eq_idxOfNth_iff_of_right_lt_count` (theorem, [line 1043](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1043))

```lean
theorem idxOfNth_eq_idxOfNth_iff_of_right_lt_count [BEq α] {xs : List α}
    (hm : m < xs.count x) : xs.idxOfNth x n = xs.idxOfNth x m ↔ n = m
```

`List.idxOfNth_eq_idxOfNth_of_ge_countP_ge_countP` (theorem, [line 1047](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1047))

```lean
theorem idxOfNth_eq_idxOfNth_of_ge_countP_ge_countP [BEq α] {xs : List α}
    (hn : xs.count x ≤ n) (hm : xs.count x ≤ m) : xs.idxOfNth x n = xs.idxOfNth x m
```

> ## countPBefore

`List.countPBefore_nil` (theorem, [line 1053](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1053))

```lean
theorem countPBefore_nil : ([] : List α).countPBefore p n = 0
```

`List.countPBefore_cons` (theorem, [line 1056](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1056))

```lean
theorem countPBefore_cons {a : α} :
    (a :: xs).countPBefore p i =
    if i = 0 then 0 else if p a then xs.countPBefore p (i - 1) + 1
    else xs.countPBefore p (i - 1)
```

`List.countPBefore_cons_zero` (theorem, [line 1064](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1064))

```lean
theorem countPBefore_cons_zero {a : α} :
    (a :: xs).countPBefore p 0 = 0
```

`List.countPBefore_cons_succ` (theorem, [line 1067](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1067))

```lean
theorem countPBefore_cons_succ {a : α} :
    (a :: xs).countPBefore p (i + 1) =
    if p a then xs.countPBefore p i + 1 else xs.countPBefore p i
```

`List.countPBefore_zero` (theorem, [line 1071](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1071))

```lean
theorem countPBefore_zero :
    (xs : List α).countPBefore p 0 = 0
```

`List.countPBefore_succ` (theorem, [line 1075](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1075))

```lean
theorem countPBefore_succ :
    (xs : List α).countPBefore p (i + 1) =
    if h : xs = [] then 0
    else if p (xs.head h) then xs.tail.countPBefore p i + 1
    else xs.tail.countPBefore p i
```

`List.countPBefore_cons_succ_of_neg` (theorem, [line 1081](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1081))

```lean
theorem countPBefore_cons_succ_of_neg {a : α} (h : p a = false) :
    (a :: xs).countPBefore p (i + 1) = xs.countPBefore p i
```

`List.countPBefore_cons_succ_of_pos` (theorem, [line 1084](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1084))

```lean
theorem countPBefore_cons_succ_of_pos {a : α} (h : p a) :
    (a :: xs).countPBefore p (i + 1) = xs.countPBefore p i + 1
```

`List.countPBefore_eq_countP_take` (theorem, [line 1087](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1087))

```lean
theorem countPBefore_eq_countP_take : (xs : List α).countPBefore p i = (xs.take i).countP p
```

`List.countPBefore_of_ge_length` (theorem, [line 1090](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1090))

```lean
theorem countPBefore_of_ge_length {xs : List α} (hi : xs.length ≤ i) :
    xs.countPBefore p i = xs.countP p
```

`List.countPBefore_length` (theorem, [line 1094](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1094))

```lean
theorem countPBefore_length {xs : List α} :
    xs.countPBefore p xs.length = xs.countP p
```

`List.findIdxNth_countPBefore_of_lt_length_of_pos` (theorem, [line 1098](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1098))

```lean
theorem findIdxNth_countPBefore_of_lt_length_of_pos {xs : List α} {h : i < xs.length}
    (hip : p xs[i]) : xs.findIdxNth p (xs.countPBefore p i) = i
```

`List.countPBefore_findIdxNth_of_lt_countP` (theorem, [line 1103](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1103))

```lean
theorem countPBefore_findIdxNth_of_lt_countP {xs : List α} :
    n < xs.countP p → xs.countPBefore p (xs.findIdxNth p n) = n
```

`List.pos_iff_exists_findIdxNth` (theorem, [line 1107](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1107))

```lean
theorem pos_iff_exists_findIdxNth {xs : List α} {h : i < xs.length} :
    p xs[i] ↔ ∃ n, xs.findIdxNth p n = i
```

`List.countPBefore_le_countP` (theorem, [line 1110](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1110))

```lean
theorem countPBefore_le_countP {xs : List α} (p : α → Bool) :
    xs.countPBefore p i ≤ xs.countP p
```

`List.countPBefore_mono` (theorem, [line 1115](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1115))

```lean
theorem countPBefore_mono {xs : List α} (hij : i ≤ j) :
    xs.countPBefore p i ≤ xs.countPBefore p j
```

`List.countPBefore_lt_countP_of_lt_length_of_pos` (theorem, [line 1120](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1120))

```lean
theorem countPBefore_lt_countP_of_lt_length_of_pos {xs : List α} {h : i < xs.length}
    (hip : p xs[i]) : xs.countPBefore p i < xs.countP p
```

> ## countBefore

`List.countBefore_nil` (theorem, [line 1128](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1128))

```lean
theorem countBefore_nil [BEq α] : ([] : List α).countBefore x i = 0
```

`List.countBefore_cons` (theorem, [line 1131](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1131))

```lean
theorem countBefore_cons [BEq α] {a : α} :
    (a :: xs).countBefore x i =
    if i = 0 then 0 else if a == x then xs.countBefore x (i - 1) + 1
    else xs.countBefore x (i - 1)
```

`List.countBefore_zero` (theorem, [line 1136](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1136))

```lean
theorem countBefore_zero [BEq α] : (xs : List α).countBefore p 0 = 0
```

`List.countBefore_cons_succ` (theorem, [line 1138](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1138))

```lean
theorem countBefore_cons_succ {a : α} [BEq α] :
    (a :: xs).countBefore x (i + 1) = xs.countBefore x i + if a == x then 1 else 0
```

`List.countBefore_cons_succ_of_not_beq` (theorem, [line 1141](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1141))

```lean
theorem countBefore_cons_succ_of_not_beq [BEq α] {a : α} (h : (a == x) = false):
    (a :: xs).countBefore x (i + 1) = xs.countBefore x i
```

`List.countBefore_cons_succ_of_beq` (theorem, [line 1144](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1144))

```lean
theorem countBefore_cons_succ_of_beq {a : α} [BEq α] (h : a == x) :
    (a :: xs).countBefore x (i + 1) = xs.countBefore x i + 1
```

`List.countBefore_eq_count_take` (theorem, [line 1147](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1147))

```lean
theorem countBefore_eq_count_take [BEq α] :
    (xs : List α).countBefore x i = (xs.take i).count x
```

`List.countBefore_idxOfNth_of_lt_count` (theorem, [line 1152](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1152))

```lean
theorem countBefore_idxOfNth_of_lt_count [BEq α] {xs : List α} (hn : n < xs.count x) :
     xs.countBefore x (xs.idxOfNth x n) = n
```

`List.idxOfNth_countBefore_of_lt_length_of_beq` (theorem, [line 1156](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1156))

```lean
theorem idxOfNth_countBefore_of_lt_length_of_beq [BEq α] {xs : List α} {h : i < xs.length}
    (hip : xs[i] == x) : xs.idxOfNth x (xs.countBefore x i) = i
```

`List.idxOfNth_countBefore_getElem` (theorem, [line 1161](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1161))

```lean
theorem idxOfNth_countBefore_getElem [BEq α] [ReflBEq α] {xs : List α}
    {h : i < xs.length} : xs.idxOfNth xs[i] (xs.countBefore xs[i] i) = i
```

`List.beq_iff_exists_findIdxNth` (theorem, [line 1165](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1165))

```lean
theorem beq_iff_exists_findIdxNth [BEq α] {xs : List α} {h : i < xs.length} :
    xs[i] == x ↔ ∃ n, xs.idxOfNth x n = i
```

`List.countBefore_le_count` (theorem, [line 1168](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1168))

```lean
theorem countBefore_le_count [BEq α] {xs : List α} :
    xs.countBefore x i ≤ xs.count x
```

`List.countBefore_lt_count_of_lt_length_of_beq` (theorem, [line 1172](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1172))

```lean
theorem countBefore_lt_count_of_lt_length_of_beq [BEq α] {xs : List α} {h : i < xs.length}
    (hip : xs[i] == x) : xs.countBefore x i < xs.count x
```

`List.countBefore_lt_count_getElem` (theorem, [line 1177](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1177))

```lean
theorem countBefore_lt_count_getElem [BEq α] [ReflBEq α] {xs : List α} {h : i < xs.length} :
    xs.countBefore xs[i] i < xs.count xs[i]
```

`List.countBefore_of_ge_length` (theorem, [line 1183](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1183))

```lean
theorem countBefore_of_ge_length [BEq α] {xs : List α} (hi : xs.length ≤ i) :
    xs.countBefore x i = xs.count x
```

> ## insertP

`List.insertP_loop` (theorem, [line 1188](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1188))

```lean
theorem insertP_loop (a : α) (l r : List α) :
    insertP.loop p a l r = reverseAux r (insertP p a l)
```

`List.insertP_nil` (theorem, [line 1193](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1193))

```lean
theorem insertP_nil (p : α → Bool) (a) : insertP p a [] = [a]
```

`List.insertP_cons_pos` (theorem, [line 1195](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1195))

```lean
theorem insertP_cons_pos (p : α → Bool) (a b l) (h : p b) :
    insertP p a (b :: l) = a :: b :: l
```

`List.insertP_cons_neg` (theorem, [line 1199](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1199))

```lean
theorem insertP_cons_neg (p : α → Bool) (a b l) (h : ¬ p b) :
    insertP p a (b :: l) = b :: insertP p a l
```

`List.length_insertP` (theorem, [line 1203](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1203))

```lean
theorem length_insertP (p : α → Bool) (a l) : (insertP p a l).length = l.length + 1
```

`List.mem_insertP` (theorem, [line 1207](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1207))

```lean
theorem mem_insertP (p : α → Bool) (a l) : a ∈ insertP p a l
```

> ## dropPrefix?, dropSuffix?, dropInfix?

`List.dropPrefix?_nil` (theorem, [line 1215](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1215))

```lean
theorem dropPrefix?_nil [BEq α] {p : List α} : dropPrefix? p [] = some p
```

`List.dropPrefix?_eq_some_iff` (theorem, [line 1218](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1218))

```lean
theorem dropPrefix?_eq_some_iff [BEq α] {l p s : List α} :
    dropPrefix? l p = some s ↔ ∃ p', l = p' ++ s ∧ p' == p
```

`List.dropPrefix?_append_of_beq` (theorem, [line 1238](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1238))

```lean
theorem dropPrefix?_append_of_beq [BEq α] {l₁ l₂ : List α} (p : List α) (h : l₁ == l₂) :
    dropPrefix? (l₁ ++ p) l₂ = some p
```

`List.dropSuffix?_eq_some_iff` (theorem, [line 1242](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1242))

```lean
theorem dropSuffix?_eq_some_iff [BEq α] {l p s : List α} :
    dropSuffix? l s = some p ↔ ∃ s', l = p ++ s' ∧ s' == s
```

`List.dropSuffix?_nil` (theorem, [line 1253](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1253))

```lean
theorem dropSuffix?_nil [BEq α] {s : List α} : dropSuffix? s [] = some s
```

`List.dropInfix?_go_eq_some_iff` (theorem, [line 1256](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1256))

```lean
theorem dropInfix?_go_eq_some_iff [BEq α] {i l acc p s : List α} :
    dropInfix?.go i l acc = some (p, s) ↔ ∃ p',
      p = acc.reverse ++ p' ∧
      -- `i` is an infix up to `==`
      (∃ i', l = p' ++ i' ++ s ∧ i' == i) ∧
        -- and there is no shorter prefix for which that is the case
        (∀ p'' i'' s'', l = p'' ++ i'' ++ s'' → i'' == i → p''.length ≥ p'.length)
```

`List.dropInfix?_eq_some_iff` (theorem, [line 1323](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1323))

```lean
theorem dropInfix?_eq_some_iff [BEq α] {l i p s : List α} :
    dropInfix? l i = some (p, s) ↔
      -- `i` is an infix up to `==`
      (∃ i', l = p ++ i' ++ s ∧ i' == i) ∧
        -- and there is no shorter prefix for which that is the case
        (∀ p' i' s', l = p' ++ i' ++ s' → i' == i → p'.length ≥ p.length)
```

`List.dropInfix?_nil` (theorem, [line 1333](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1333))

```lean
theorem dropInfix?_nil [BEq α] {s : List α} : dropInfix? s [] = some ([], s)
```

> ## IsPrefixOf?, IsSuffixOf?

`List.isSome_isPrefixOf?_eq_isPrefixOf` (theorem, [line 1338](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1338))

```lean
theorem isSome_isPrefixOf?_eq_isPrefixOf [BEq α] (xs ys : List α) :
    (xs.isPrefixOf? ys).isSome = xs.isPrefixOf ys
```

`List.isPrefixOf?_eq_some_iff_append_eq` (theorem, [line 1347](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1347))

```lean
theorem isPrefixOf?_eq_some_iff_append_eq [BEq α] [LawfulBEq α] {xs ys zs : List α} :
    xs.isPrefixOf? ys = some zs ↔ xs ++ zs = ys
```

`List.append_eq_of_isPrefixOf?_eq_some` (theorem, [line 1353](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1353))

```lean
theorem append_eq_of_isPrefixOf?_eq_some [BEq α] [LawfulBEq α] {xs ys zs : List α}
    (h : xs.isPrefixOf? ys = some zs) : xs ++ zs = ys
```

`List.isSome_isSuffixOf?_eq_isSuffixOf` (theorem, [line 1356](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1356))

```lean
theorem isSome_isSuffixOf?_eq_isSuffixOf [BEq α] (xs ys : List α) :
    (xs.isSuffixOf? ys).isSome = xs.isSuffixOf ys
```

`List.isSuffixOf?_eq_some_iff_append_eq` (theorem, [line 1360](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1360))

```lean
theorem isSuffixOf?_eq_some_iff_append_eq [BEq α] [LawfulBEq α] {xs ys zs : List α} :
    xs.isSuffixOf? ys = some zs ↔ zs ++ xs = ys
```

`List.append_eq_of_isSuffixOf?_eq_some` (theorem, [line 1373](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1373))

```lean
theorem append_eq_of_isSuffixOf?_eq_some [BEq α] [LawfulBEq α] {xs ys zs : List α}
    (h : xs.isSuffixOf? ys = some zs) : zs ++ xs = ys
```

> ## finRange

`List.get_finRange` (theorem, [line 1378](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1378))

```lean
theorem get_finRange (i : Fin (finRange n).length) :
    (finRange n).get i = Fin.cast length_finRange i
```

`List.finRange_eq_nil_iff` (theorem, [line 1382](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1382))

```lean
theorem finRange_eq_nil_iff : finRange n = [] ↔ n = 0
```

`List.finRange_eq_pmap_range` (theorem, [line 1385](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1385))

```lean
theorem finRange_eq_pmap_range : finRange n = (range n).pmap Fin.mk (by simp)
```

`List.map_get_finRange` (theorem, [line 1389](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1389))

```lean
theorem map_get_finRange (l : List α) : (finRange l.length).map l.get = l
```

`List.map_getElem_finRange` (theorem, [line 1393](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1393))

```lean
theorem map_getElem_finRange (l : List α) : (finRange l.length).map (l[·.1]) = l
```

`List.map_coe_finRange_eq_range` (theorem, [line 1397](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1397))

```lean
theorem map_coe_finRange_eq_range : (finRange n).map (↑·) = List.range n
```

> ## sum/prod

`List.prod_one_cons` (theorem, [line 1402](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1402))

```lean
theorem prod_one_cons [Mul α] [One α] [Std.LawfulLeftIdentity (α := α) (· * ·) 1] {l : List α} :
    (1 :: l).prod = l.prod
```

`List.prod_pair` (theorem, [line 1405](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1405))

```lean
theorem prod_pair [Mul α] [One α] [Std.LawfulRightIdentity (α := α) (· * ·) 1] {a b : α} :
  [a, b].prod = a * b
```

`List.prod_concat` (theorem, [line 1408](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1408))

```lean
theorem prod_concat [Mul α] [One α] [Std.LawfulIdentity (α := α) (· * ·) 1]
    [Std.Associative (α := α) (· * ·)] {l : List α} {a : α} :
    (l.concat a).prod = l.prod * a
```

`List.prod_flatten` (theorem, [line 1413](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1413))

```lean
theorem prod_flatten [Mul α] [One α] [Std.LawfulIdentity (α := α) (· * ·) 1]
    [Std.Associative (α := α) (· * ·)] {l : List (List α)} :
    l.flatten.prod = (l.map prod).prod
```

`List.sum_zero_cons` (theorem, [line 1418](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1418))

```lean
theorem sum_zero_cons [Add α] [Zero α] [Std.LawfulLeftIdentity (α := α) (· + ·) 0] {l : List α} :
    (0 :: l).sum = l.sum
```

`List.sum_pair` (theorem, [line 1421](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1421))

```lean
theorem sum_pair [Add α] [Zero α] [Std.LawfulRightIdentity (α := α) (· + ·) 0] {a b : α} :
  [a, b].sum = a + b
```

`List.sum_concat` (theorem, [line 1424](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1424))

```lean
theorem sum_concat [Add α] [Zero α] [Std.LawfulIdentity (α := α) (· + ·) 0]
    [Std.Associative (α := α) (· + ·)] {l : List α} {a : α} :
    (l.concat a).sum = l.sum + a
```

`List.sum_flatten` (theorem, [line 1429](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1429))

```lean
theorem sum_flatten [Add α] [Zero α] [Std.LawfulIdentity (α := α) (· + ·) 0]
    [Std.Associative (α := α) (· + ·)] {l : List (List α)} :
    l.flatten.sum = (l.map sum).sum
```

`List.sum_take_add_sum_drop` (theorem, [line 1435](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1435))

```lean
theorem sum_take_add_sum_drop [Add α] [Zero α]
    [Std.LawfulIdentity (α := α) (· + ·) 0] [Std.Associative (α := α) (· + ·)]
    (l : List α) (n : Nat) :
    (l.take n).sum + (l.drop n).sum = l.sum
```

`List.prod_take_mul_prod_drop` (theorem, [line 1442](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1442))

```lean
theorem prod_take_mul_prod_drop [Mul α] [One α]
    [Std.LawfulIdentity (α := α) (· * ·) 1] [Std.Associative (α := α) (· * ·)]
    (l : List α) (n : Nat) :
    (l.take n).prod * (l.drop n).prod = l.prod
```

`List.take_succ_drop` (theorem, [line 1448](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1448))

```lean
theorem take_succ_drop {l : List α} {n stop : Nat}
    (h : n < l.length - stop) :
    (l.drop stop |>.take (n + 1)) = (l.drop stop |>.take n) ++ [l[stop + n]'(by omega)]
```

> ## max!/min!

`List.max!_eq_max?_getD` (theorem, [line 1457](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1457))

```lean
theorem max!_eq_max?_getD [Inhabited α] {l : List α} [Max α] :
    l.max! = (l.max?).getD (default : α)
```

`List.max!_eq_max_of_ne_nil` (theorem, [line 1460](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1460))

```lean
theorem max!_eq_max_of_ne_nil [Inhabited α] [Max α] (l : List α) (hl : l ≠ []) :
    l.max! = l.max hl
```

`List.max!_nil` (theorem, [line 1467](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1467))

```lean
theorem max!_nil [Inhabited α] [Max α] : ([] : List α).max! = default
```

`List.min!_eq_min?_getD` (theorem, [line 1470](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1470))

```lean
theorem min!_eq_min?_getD [Inhabited α] {l : List α} [Min α] :
    l.min! = (l.min?).getD (default : α)
```

`List.min!_eq_min_of_ne_nil` (theorem, [line 1473](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1473))

```lean
theorem min!_eq_min_of_ne_nil [Inhabited α] [Min α] (l : List α) (hl : l ≠ []) :
    l.min! = l.min hl
```

`List.min!_nil` (theorem, [line 1480](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1480))

```lean
theorem min!_nil [Inhabited α] [Min α] : ([] : List α).min! = default
```

> ## swapAt

`List.swapAt_def` (theorem, [line 1484](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1484))

```lean
theorem swapAt_def : swapAt xs i v = (xs[i]?.getD v, xs.set i v)
```

> ## swap

`List.swap_nil` (theorem, [line 1488](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1488))

```lean
theorem swap_nil : ([] : List α).swap i j = []
```

`List.swap_cons` (theorem, [line 1490](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1490))

```lean
theorem swap_cons :
    (a :: xs).swap (i + 1) (j + 1) = a :: xs.swap i j
```

`List.swap_cons_zero_left` (theorem, [line 1493](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1493))

```lean
theorem swap_cons_zero_left :
    (a :: xs).swap 0 (j + 1) = xs[j]?.getD a :: xs.set j a
```

`List.swap_cons_zero_right` (theorem, [line 1496](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1496))

```lean
theorem swap_cons_zero_right :
    (a :: xs).swap (i + 1) 0 = xs[i]?.getD a :: xs.set i a
```

`List.swap_eq` (theorem, [line 1499](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1499))

```lean
theorem swap_eq {xs : List α}  :
    xs.swap i j = if h : i < xs.length ∧ j < xs.length then
    (xs.set i xs[j]).set j xs[i] else xs
```

`List.swap_eq_of_ge_left` (theorem, [line 1506](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1506))

```lean
theorem swap_eq_of_ge_left {xs : List α} (h : xs.length ≤ i) : xs.swap i j = xs
```

`List.swap_eq_of_ge_right` (theorem, [line 1509](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1509))

```lean
theorem swap_eq_of_ge_right {xs : List α} (h : xs.length ≤ j) : xs.swap i j = xs
```

`List.swap_eq_of_lt` (theorem, [line 1512](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1512))

```lean
theorem swap_eq_of_lt {xs : List α} (hi :  i < xs.length) (hj : j < xs.length) :
    xs.swap i j = (xs.set i xs[j]).set j xs[i]
```

`List.swap_self` (theorem, [line 1516](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1516))

```lean
theorem swap_self {xs : List α} {i : Nat} : xs.swap i i = xs
```

`List.swap_comm` (theorem, [line 1521](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1521))

```lean
theorem swap_comm {xs : List α} {i j : Nat} : xs.swap i j = xs.swap j i
```

`List.length_swap` (theorem, [line 1531](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1531))

```lean
theorem length_swap {xs : List α} : (xs.swap i j).length = xs.length
```

`List.getElem_swap_left` (theorem, [line 1538](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1538))

```lean
theorem getElem_swap_left {xs : List α} {i j : Nat} (hi : i < (xs.swap i j).length) :
    (xs.swap i j)[i] = if hj : j < xs.length then xs[j] else xs[i]'(length_swap ▸ hi)
```

`List.getElem_swap_right` (theorem, [line 1545](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1545))

```lean
theorem getElem_swap_right {xs : List α} {i j : Nat} (hj : j < (xs.swap i j).length) :
    (xs.swap i j)[j] = if hi : i < xs.length then xs[i] else xs[j]'(length_swap ▸ hj)
```

`List.getElem_swap_of_ne` (theorem, [line 1549](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1549))

```lean
theorem getElem_swap_of_ne {xs : List α} {i j k : Nat} (hik : k ≠ i) (hjk : k ≠ j)
    (hk : k < (xs.swap i j).length) : (xs.swap i j)[k] = xs[k]'(length_swap ▸ hk)
```

`List.getElem_swap_left_of_lt` (theorem, [line 1557](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1557))

```lean
theorem getElem_swap_left_of_lt {xs : List α} {i j : Nat} (hj : j < xs.length)
    (hi : i < (xs.swap i j).length) : (xs.swap i j)[i] = xs[j]
```

`List.getElem_swap_right_of_lt` (theorem, [line 1561](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1561))

```lean
theorem getElem_swap_right_of_lt {xs : List α} {i j : Nat} (hi : i < xs.length)
    (hj : j < (xs.swap i j).length) : (xs.swap i j)[j] = xs[i]
```

`List.getElem_swap` (theorem, [line 1566](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1566))

```lean
theorem getElem_swap {xs : List α} {i j k : Nat}
    (hk : k < (xs.swap i j).length) : (xs.swap i j)[k] =
    if h₁ : k = i ∧ j < xs.length then xs[j] else if h₂ : k = j ∧ i < xs.length then xs[i]
    else xs[k]'(length_swap ▸ hk)
```

`List.swap_swap` (theorem, [line 1577](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1577))

```lean
theorem swap_swap {xs : List α} {i j : Nat} : (xs.swap i j).swap i j = xs
```

`List.swap_swap_flip` (theorem, [line 1580](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1580))

```lean
theorem swap_swap_flip {xs : List α} {i j : Nat} :
    (xs.swap i j).swap j i = xs
```

> ## toChunks

`List.toChunks_nil` (theorem, [line 1650](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1650))

```lean
theorem toChunks_nil (n : Nat) : ([] : List α).toChunks n = []
```

`List.toChunks_zero` (theorem, [line 1653](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1653))

```lean
theorem toChunks_zero {xs : List α} (h : xs ≠ []) : xs.toChunks 0 = [xs]
```

`List.toChunks_eq_take_cons` (theorem, [line 1659](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1659))

> One step of `toChunks`: the first chunk and the chunks of the rest.

```lean
theorem toChunks_eq_take_cons {n : Nat} (hn : 0 < n) {xs : List α} (h : n ≤ xs.length) :
    xs.toChunks n = xs.take n :: (xs.drop n).toChunks n
```

`List.toChunks_of_length_le` (theorem, [line 1663](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1663))

```lean
theorem toChunks_of_length_le {n : Nat} {xs : List α} (h0 : xs ≠ []) (h : xs.length ≤ n) :
    xs.toChunks n = [xs]
```

`List.flatten_toChunks` (theorem, [line 1681](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1681))

```lean
theorem flatten_toChunks (n : Nat) (xs : List α) : (xs.toChunks n).flatten = xs
```

`List.length_toChunks` (theorem, [line 1689](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1689))

```lean
theorem length_toChunks {n : Nat} (hn : 0 < n) (xs : List α) :
    (xs.toChunks n).length = (xs.length + n - 1) / n
```

`List.length_pos_of_mem_toChunks` (theorem, [line 1719](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1719))

```lean
theorem length_pos_of_mem_toChunks {n : Nat} {xs c : List α} (h : c ∈ xs.toChunks n) :
    0 < c.length
```

`List.length_le_of_mem_toChunks` (theorem, [line 1730](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1730))

```lean
theorem length_le_of_mem_toChunks {n : Nat} (hn : 0 < n) {xs c : List α}
    (h : c ∈ xs.toChunks n) : c.length ≤ n
```

`List.length_getElem_toChunks` (theorem, [line 1771](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean#L1771))

```lean
theorem length_getElem_toChunks {n : Nat} {xs : List α} {i : Nat}
    (hi : i + 1 < (xs.toChunks n).length) : (xs.toChunks n)[i].length = n
```

## Depends on

- [Additional definitions on `ForInStep`](../../../../control/forinstep/basic.md)
- [Definitions on `List`](basic.md)

## Proof depends on

- [Additional theorems on `ForInStep`](../../../../control/forinstep/lemmas.md)

## Sources

- [Batteries/Data/List/Lemmas.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/List/Lemmas.lean)
- [Declaration ledger](../../../../../../sources/batteries/Batteries.Data.List.Lemmas.json)
