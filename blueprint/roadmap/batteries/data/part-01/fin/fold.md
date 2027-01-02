---
catalog: module
lean: Fin.dfoldrM_loop_zero, Fin.dfoldrM_loop_succ, Fin.dfoldrM_loop, Fin.dfoldrM_zero, Fin.dfoldrM_succ, Fin.dfoldrM_eq_foldrM, Fin.dfoldr_eq_dfoldrM, Fin.dfoldr_zero, Fin.dfoldr_succ, Fin.dfoldr_succ_last, Fin.dfoldr_eq_foldr, Fin.dfoldlM_loop_lt, Fin.dfoldlM_loop_eq, Fin.dfoldlM_zero, Fin.dfoldlM_loop, Fin.dfoldlM_succ, Fin.dfoldlM_eq_foldlM, Fin.dfoldl_zero, Fin.dfoldl_succ, Fin.dfoldl_succ_last, Fin.dfoldl_eq_dfoldlM, Fin.dfoldl_eq_foldl, Fin.foldl_eq_foldl_finRange, Fin.foldr_eq_foldr_finRange
statement: formalized
proof: formalized
---

# Lemmas about `Fin` folds

`Batteries.Data.Fin.Fold`, in [Batteries/Data/Fin/Fold.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean), by François G. Dorais, Quang Dao.

> ## dfoldrM

`Fin.dfoldrM_loop_zero` (theorem, [line 20](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L20))

```lean
theorem dfoldrM_loop_zero [Monad m] (f : (i : Fin n) → α i.succ → m (α i.castSucc)) (x) :
    dfoldrM.loop n α f 0 h x = pure x
```

`Fin.dfoldrM_loop_succ` (theorem, [line 23](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L23))

```lean
theorem dfoldrM_loop_succ [Monad m] (f : (i : Fin n) → α i.succ → m (α i.castSucc)) (x) :
    dfoldrM.loop n α f (i+1) h x = f ⟨i, by omega⟩ x >>= dfoldrM.loop n α f i (by omega)
```

`Fin.dfoldrM_loop` (theorem, [line 28](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L28))

```lean
theorem dfoldrM_loop [Monad m] [LawfulMonad m] (f : (i : Fin (n+1)) → α i.succ → m (α i.castSucc))
    (x) : dfoldrM.loop (n+1) α f (i+1) h x =
      dfoldrM.loop n (α ∘ succ) (f ·.succ) i (by omega) x >>= f 0
```

`Fin.dfoldrM_zero` (theorem, [line 40](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L40))

```lean
theorem dfoldrM_zero [Monad m] (f : (i : Fin 0) → α i.succ → m (α i.castSucc)) (x) :
    dfoldrM 0 α f x = pure x
```

`Fin.dfoldrM_succ` (theorem, [line 43](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L43))

```lean
theorem dfoldrM_succ [Monad m] [LawfulMonad m] (f : (i : Fin (n+1)) → α i.succ → m (α i.castSucc))
    (x) : dfoldrM (n+1) α f x = dfoldrM n (α ∘ succ) (f ·.succ) x >>= f 0
```

`Fin.dfoldrM_eq_foldrM` (theorem, [line 46](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L46))

```lean
theorem dfoldrM_eq_foldrM [Monad m] [LawfulMonad m] (f : (i : Fin n) → α → m α) (x) :
    dfoldrM n (fun _ => α) f x = foldrM n f x
```

`Fin.dfoldr_eq_dfoldrM` (theorem, [line 52](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L52))

```lean
theorem dfoldr_eq_dfoldrM (f : (i : Fin n) → α i.succ → α i.castSucc) (x) :
    dfoldr n α f x = dfoldrM (m:=Id) n α f x
```

> ## dfoldr

`Fin.dfoldr_zero` (theorem, [line 57](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L57))

```lean
theorem dfoldr_zero (f : (i : Fin 0) → α i.succ → α i.castSucc) (x) :
    dfoldr 0 α f x = x
```

`Fin.dfoldr_succ` (theorem, [line 60](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L60))

```lean
theorem dfoldr_succ (f : (i : Fin (n+1)) → α i.succ → α i.castSucc) (x) :
    dfoldr (n+1) α f x = f 0 (dfoldr n (α ∘ succ) (f ·.succ) x)
```

`Fin.dfoldr_succ_last` (theorem, [line 64](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L64))

```lean
theorem dfoldr_succ_last {n : Nat} {α : Fin (n+2) → Sort _}
    (f : (i : Fin (n+1)) → α i.succ → α i.castSucc) (x : α (last (n+1))) :
      dfoldr (n+1) α f x = dfoldr n (α ∘ castSucc) (f ·.castSucc) (f (last n) x)
```

`Fin.dfoldr_eq_foldr` (theorem, [line 71](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L71))

```lean
theorem dfoldr_eq_foldr (f : (i : Fin n) → α → α) (x) :
    dfoldr n (fun _ => α) f x = foldr n f x
```

> ## dfoldlM

`Fin.dfoldlM_loop_lt` (theorem, [line 79](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L79))

```lean
theorem dfoldlM_loop_lt [Monad m] (f : ∀ (i : Fin n), α i.castSucc → m (α i.succ)) (h : i < n) (x) :
    dfoldlM.loop n α f i (Nat.lt_add_right 1 h) x =
      (f ⟨i, h⟩ x) >>= (dfoldlM.loop n α f (i+1) (Nat.add_lt_add_right h 1))
```

`Fin.dfoldlM_loop_eq` (theorem, [line 84](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L84))

```lean
theorem dfoldlM_loop_eq [Monad m] (f : ∀ (i : Fin n), α i.castSucc → m (α i.succ)) (x) :
    dfoldlM.loop n α f n (Nat.le_refl _) x = pure x
```

`Fin.dfoldlM_zero` (theorem, [line 89](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L89))

```lean
theorem dfoldlM_zero [Monad m] (f : (i : Fin 0) → α i.castSucc → m (α i.succ)) (x) :
    dfoldlM 0 α f x = pure x
```

`Fin.dfoldlM_loop` (theorem, [line 92](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L92))

```lean
theorem dfoldlM_loop [Monad m] (f : (i : Fin (n+1)) → α i.castSucc → m (α i.succ)) (h : i < n+1)
    (x) : dfoldlM.loop (n+1) α f i (Nat.lt_add_right 1 h) x =
      f ⟨i, h⟩ x >>= (dfoldlM.loop n (α ∘ succ) (f ·.succ ·) i h .)
```

`Fin.dfoldlM_succ` (theorem, [line 105](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L105))

```lean
theorem dfoldlM_succ [Monad m] (f : (i : Fin (n+1)) → α i.castSucc → m (α i.succ)) (x) :
    dfoldlM (n+1) α f x = f 0 x >>= (dfoldlM n (α ∘ succ) (f ·.succ ·) .)
```

`Fin.dfoldlM_eq_foldlM` (theorem, [line 109](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L109))

```lean
theorem dfoldlM_eq_foldlM [Monad m] (f : (i : Fin n) → α → m α) (x : α) :
    dfoldlM n (fun _ => α) f x = foldlM n (fun x i => f i x) x
```

> ## dfoldl

`Fin.dfoldl_zero` (theorem, [line 119](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L119))

```lean
theorem dfoldl_zero (f : (i : Fin 0) → α i.castSucc → α i.succ) (x) :
    dfoldl 0 α f x = x
```

`Fin.dfoldl_succ` (theorem, [line 122](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L122))

```lean
theorem dfoldl_succ (f : (i : Fin (n+1)) → α i.castSucc → α i.succ) (x) :
    dfoldl (n+1) α f x = dfoldl n (α ∘ succ) (f ·.succ ·) (f 0 x)
```

`Fin.dfoldl_succ_last` (theorem, [line 126](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L126))

```lean
theorem dfoldl_succ_last (f : (i : Fin (n+1)) → α i.castSucc → α i.succ) (x) :
    dfoldl (n+1) α f x = f (last n) (dfoldl n (α ∘ castSucc) (f ·.castSucc ·) x)
```

`Fin.dfoldl_eq_dfoldlM` (theorem, [line 133](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L133))

```lean
theorem dfoldl_eq_dfoldlM (f : (i : Fin n) → α i.castSucc → α i.succ) (x) :
    dfoldl n α f x = dfoldlM (m := Id) n α f x
```

`Fin.dfoldl_eq_foldl` (theorem, [line 136](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L136))

```lean
theorem dfoldl_eq_foldl (f : Fin n → α → α) (x : α) :
    dfoldl n (fun _ => α) f x = foldl n (fun x i => f i x) x
```

> ## `Fin.fold{l/r}{M}` equals `List.fold{l/r}{M}`

`Fin.foldl_eq_foldl_finRange` (theorem, [line 146](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L146))

```lean
theorem foldl_eq_foldl_finRange (f : α → Fin n → α) (x) :
    foldl n f x = (List.finRange n).foldl f x
```

`Fin.foldr_eq_foldr_finRange` (theorem, [line 152](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean#L152))

```lean
theorem foldr_eq_foldr_finRange (f : Fin n → α → α) (x) :
    foldr n f x = (List.finRange n).foldr f x
```

## Depends on

- [Fin/Basic](basic.md)

## Sources

- [Batteries/Data/Fin/Fold.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Fin/Fold.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Fin.Fold.json)
