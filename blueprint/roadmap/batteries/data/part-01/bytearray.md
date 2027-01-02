---
catalog: module
lean: ByteArray.getElem_eq_data_getElem, ByteArray.uset_eq_set, ByteArray.data_mkEmpty, ByteArray.get_push_eq, ByteArray.get_push_lt, ByteArray.size_set, ByteArray.get_set_eq, ByteArray.get_set_ne, ByteArray.set_set, ByteArray.data_copySlice, ByteArray.get_append_left, ByteArray.get_append_right, ByteArray.get_extract_aux, ByteArray.get_extract, ByteArray.ofFn, ByteArray.ofFn_zero, ByteArray.ofFn_succ, ByteArray.data_ofFn, ByteArray.size_ofFn, ByteArray.get_ofFn, ByteArray.getElem_ofFn, ByteArray.mapMUnsafe, ByteArray.mapM, ByteArray.map, ByteArray.mapM_eq_mk_mapM, ByteArray.data_mapM, ByteArray.mapM_empty, ByteArray.data_map, ByteArray.mapM_pure, ByteArray.size_map, ByteArray.getElem_map, ByteArray.map_empty, ByteArray.map_id, ByteArray.map_id', ByteArray.map_map, ByteArray.map_push, ByteArray.map_append, ByteArray.map_ofFn
statement: formalized
proof: formalized
---

# Lemmas about `ByteArray`

`Batteries.Data.ByteArray`, in [Batteries/Data/ByteArray.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean), by François G. Dorais.

`ByteArray.getElem_eq_data_getElem` (theorem, [line 21](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L21))

```lean
theorem getElem_eq_data_getElem (a : ByteArray) (h : i < a.size) : a[i] = a.data[i]
```

> ## uget/uset

`ByteArray.uset_eq_set` (theorem, [line 25](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L25))

```lean
theorem uset_eq_set (a : ByteArray) {i : USize} (h : i.toNat < a.size) (v : UInt8) :
    a.uset i v h = a.set i.toNat v
```

> ## empty

`ByteArray.data_mkEmpty` (theorem, [line 30](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L30))

```lean
theorem data_mkEmpty (cap) : (emptyWithCapacity cap).data = #[]
```

> ## push

`ByteArray.get_push_eq` (theorem, [line 34](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L34))

```lean
theorem get_push_eq (a : ByteArray) (x : UInt8) : (a.push x)[a.size] = x
```

`ByteArray.get_push_lt` (theorem, [line 37](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L37))

```lean
theorem get_push_lt (a : ByteArray) (x : UInt8) (i : Nat) (h : i < a.size) :
    (a.push x)[i]'(size_push .. ▸ Nat.lt_succ_of_lt h) = a[i]
```

> ## set

`ByteArray.size_set` (theorem, [line 43](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L43))

```lean
theorem size_set (a : ByteArray) (i : Fin a.size) (v : UInt8) :
    (a.set i v).size = a.size
```

`ByteArray.get_set_eq` (theorem, [line 47](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L47))

```lean
theorem get_set_eq (a : ByteArray) (i : Fin a.size) (v : UInt8) : (a.set i v)[i.val] = v
```

`ByteArray.get_set_ne` (theorem, [line 50](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L50))

```lean
theorem get_set_ne (a : ByteArray) (i : Fin a.size) (v : UInt8) (hj : j < a.size) (h : i.val ≠ j) :
    (a.set i v)[j]'(a.size_set .. ▸ hj) = a[j]
```

`ByteArray.set_set` (theorem, [line 54](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L54))

```lean
theorem set_set (a : ByteArray) (i : Fin a.size) (v v' : UInt8) :
    (a.set i v).set i v' = a.set i v'
```

> ## copySlice

`ByteArray.data_copySlice` (theorem, [line 60](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L60))

```lean
theorem data_copySlice (a i b j len exact) :
  (copySlice a i b j len exact).data = b.data.extract 0 j ++ a.data.extract i (i + len)
    ++ b.data.extract (j + min len (a.data.size - i)) b.data.size
```

> ## append

`ByteArray.get_append_left` (theorem, [line 66](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L66))

```lean
theorem get_append_left {a b : ByteArray} (hlt : i < a.size)
    (h : i < (a ++ b).size := size_append .. ▸ Nat.lt_of_lt_of_le hlt (Nat.le_add_right ..)) :
    (a ++ b)[i] = a[i]
```

`ByteArray.get_append_right` (theorem, [line 71](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L71))

```lean
theorem get_append_right {a b : ByteArray} (hle : a.size ≤ i) (h : i < (a ++ b).size)
    (h' : i - a.size < b.size := Nat.sub_lt_left_of_lt_add hle (size_append .. ▸ h)) :
    (a ++ b)[i] = b[i - a.size]
```

> ## extract

`ByteArray.get_extract_aux` (theorem, [line 78](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L78))

```lean
theorem get_extract_aux {a : ByteArray} {start stop} (h : i < (a.extract start stop).size) :
    start + i < a.size
```

`ByteArray.get_extract` (theorem, [line 83](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L83))

```lean
theorem get_extract {a : ByteArray} {start stop} (h : i < (a.extract start stop).size) :
    (a.extract start stop)[i] = a[start+i]'(get_extract_aux h)
```

> ## ofFn

`ByteArray.ofFn` (definition, [line 90](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L90))

> `ofFn f` with `f : Fin n → UInt8` returns the byte array whose `i`th element is `f i`.

```lean
def ofFn (f : Fin n → UInt8) : ByteArray
```

`ByteArray.ofFn_zero` (theorem, [line 93](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L93))

```lean
theorem ofFn_zero (f : Fin 0 → UInt8) : ofFn f = empty
```

`ByteArray.ofFn_succ` (theorem, [line 95](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L95))

```lean
theorem ofFn_succ (f : Fin (n+1) → UInt8) :
    ofFn f = (ofFn fun i => f i.castSucc).push (f (Fin.last n))
```

`ByteArray.data_ofFn` (theorem, [line 99](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L99))

```lean
theorem data_ofFn (f : Fin n → UInt8) : (ofFn f).data = .ofFn f
```

`ByteArray.size_ofFn` (theorem, [line 104](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L104))

```lean
theorem size_ofFn (f : Fin n → UInt8) : (ofFn f).size = n
```

`ByteArray.get_ofFn` (theorem, [line 107](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L107))

```lean
theorem get_ofFn (f : Fin n → UInt8) (i : Fin (ofFn f).size) :
    (ofFn f).get i = f (i.cast (size_ofFn f))
```

`ByteArray.getElem_ofFn` (theorem, [line 111](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L111))

```lean
theorem getElem_ofFn (f : Fin n → UInt8) (i) (h : i < (ofFn f).size) :
    (ofFn f)[i] = f ⟨i, size_ofFn f ▸ h⟩
```

> ## map/mapM

`ByteArray.mapMUnsafe` (definition, [line 123](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L123))

> Unsafe optimized implementation of `mapM`.
>
> This function is unsafe because it relies on the implementation limit that the size of an array is
> always less than `USize.size`.

```lean
unsafe def mapMUnsafe [Monad m] (a : ByteArray) (f : UInt8 → m UInt8) : m ByteArray
```

`ByteArray.mapM` (definition, [line 138](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L138))

> `mapM f a` applies the monadic function `f` to each element of the array.

```lean
def mapM [Monad m] (a : ByteArray) (f : UInt8 → m UInt8) : m ByteArray
```

`ByteArray.map` (definition, [line 146](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L146))

> `map f a` applies the function `f` to each element of the array.

```lean
def map (a : ByteArray) (f : UInt8 → UInt8) : ByteArray
```

`ByteArray.mapM_eq_mk_mapM` (theorem, [line 186](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L186))

> Mapping over a byte array wraps the result of mapping over its underlying array.

```lean
theorem mapM_eq_mk_mapM [Monad m] [LawfulMonad m] (a : ByteArray) (f : UInt8 → m UInt8) :
    a.mapM f = ByteArray.mk <$> a.data.mapM f
```

`ByteArray.data_mapM` (theorem, [line 197](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L197))

> Taking `data` after `mapM` gives the monadic map of the underlying array.

```lean
theorem data_mapM [Monad m] [LawfulMonad m] (a : ByteArray) (f : UInt8 → m UInt8) :
    ByteArray.data <$> a.mapM f = a.data.mapM f
```

`ByteArray.mapM_empty` (theorem, [line 202](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L202))

> Mapping a monadic function over the empty byte array returns it without effects.

```lean
theorem mapM_empty [Monad m] [LawfulMonad m] (f : UInt8 → m UInt8) :
    empty.mapM f = pure empty
```

`ByteArray.data_map` (theorem, [line 207](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L207))

> The underlying array of `a.map f` is `a.data.map f`.

```lean
theorem data_map (a : ByteArray) (f : UInt8 → UInt8) :
    (a.map f).data = a.data.map f
```

`ByteArray.mapM_pure` (theorem, [line 212](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L212))

> Mapping a pure function with `mapM` returns the result of `map` without effects.

```lean
theorem mapM_pure [Monad m] [LawfulMonad m] (a : ByteArray) (f : UInt8 → UInt8) :
    a.mapM (fun b => (pure (f b) : m UInt8)) = pure (a.map f)
```

`ByteArray.size_map` (theorem, [line 217](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L217))

> Mapping preserves the size of a byte array.

```lean
theorem size_map (a : ByteArray) (f : UInt8 → UInt8) : (a.map f).size = a.size
```

`ByteArray.getElem_map` (theorem, [line 221](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L221))

> The byte at index `i` of `a.map f` is `f` applied to the byte at index `i` of `a`.

```lean
theorem getElem_map (a : ByteArray) (f : UInt8 → UInt8) (i : Nat)
    (h : i < (a.map f).size) :
    (a.map f)[i] = f (a[i]'(by rwa [size_map] at h))
```

`ByteArray.map_empty` (theorem, [line 227](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L227))

> Mapping over the empty byte array gives the empty byte array.

```lean
theorem map_empty (f : UInt8 → UInt8) : empty.map f = empty
```

`ByteArray.map_id` (theorem, [line 231](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L231))

> Mapping `id` leaves a byte array unchanged.

```lean
theorem map_id (a : ByteArray) : a.map id = a
```

`ByteArray.map_id'` (theorem, [line 235](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L235))

> Mapping `fun b => b` leaves a byte array unchanged.

```lean
theorem map_id' (a : ByteArray) : a.map (fun b => b) = a
```

`ByteArray.map_map` (theorem, [line 239](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L239))

> Two successive maps equal a single map of the composite function.

```lean
theorem map_map (a : ByteArray) (f g : UInt8 → UInt8) :
    (a.map f).map g = a.map (g ∘ f)
```

`ByteArray.map_push` (theorem, [line 244](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L244))

> Mapping after `push` appends the mapped byte to the mapped array.

```lean
theorem map_push (a : ByteArray) (x : UInt8) (f : UInt8 → UInt8) :
    (a.push x).map f = (a.map f).push (f x)
```

`ByteArray.map_append` (theorem, [line 249](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L249))

> Mapping distributes over byte array concatenation.

```lean
theorem map_append (a b : ByteArray) (f : UInt8 → UInt8) :
    (a ++ b).map f = a.map f ++ b.map f
```

`ByteArray.map_ofFn` (theorem, [line 254](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean#L254))

> Mapping over `ofFn f` composes the map with `f`.

```lean
theorem map_ofFn (f : Fin n → UInt8) (g : UInt8 → UInt8) :
    (ofFn f).map g = ofFn (g ∘ f)
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/ByteArray.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/ByteArray.lean)
- [Declaration ledger](../../../../sources/batteries/Batteries.Data.ByteArray.json)
