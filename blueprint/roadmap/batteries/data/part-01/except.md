---
catalog: module
lean: Except.emoji, Except.map_error, Except.map_ok, Except.map_eq_ok, Except.map_eq_error, Except.mapError_error, Except.mapError_ok, Except.mapError_eq_ok, Except.mapError_eq_error, Except.pmap, Except.pmap_error, Except.pmap_ok, Except.pmap_id, Except.map_pmap, ExceptT.mk_run, ExceptT.map_mk
statement: formalized
proof: formalized
---

# Except

`Batteries.Data.Except`, in [Batteries/Data/Except.lean](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean), by Kim Morrison.

`Except.emoji` (definition, [line 15](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L15))

> Visualize an `Except` using a checkmark or a cross.

```lean
def emoji : Except ε α → String
```

`Except.map_error` (theorem, [line 19](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L19))

```lean
theorem map_error {ε : Type u} (f : α → β) (e : ε) :
    f <$> (.error e : Except ε α) = .error e
```

`Except.map_ok` (theorem, [line 22](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L22))

```lean
theorem map_ok {ε : Type u} (f : α → β) (x : α) :
    f <$> (.ok x : Except ε α) = .ok (f x)
```

`Except.map_eq_ok` (theorem, [line 25](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L25))

```lean
theorem map_eq_ok {ε : Type u} {f : α → β} {x : Except ε α} {b : β} :
    f <$> x = .ok b ↔ ∃ a, x = .ok a ∧ b = f a
```

`Except.map_eq_error` (theorem, [line 29](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L29))

```lean
theorem map_eq_error {ε : Type u} (f : α → β) {x : Except ε α} {e : ε} :
    f <$> x = .error e ↔ x = .error e
```

`Except.mapError_error` (theorem, [line 33](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L33))

```lean
theorem mapError_error {ε : Type u} (f : ε → ε') (e : ε) :
    (.error e : Except ε α).mapError f = .error (f e)
```

`Except.mapError_ok` (theorem, [line 36](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L36))

```lean
theorem mapError_ok {ε : Type u} (f : ε → ε') (x : α) :
    (.ok x : Except ε α).mapError f = .ok x
```

`Except.mapError_eq_ok` (theorem, [line 39](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L39))

```lean
theorem mapError_eq_ok {ε : Type u} {f : ε → ε'} {x : Except ε α} {a : α} :
    x.mapError f = .ok a ↔ x = .ok a
```

`Except.mapError_eq_error` (theorem, [line 43](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L43))

```lean
theorem mapError_eq_error {ε : Type u} {f : ε → ε'} {x : Except ε α} {e' : ε'} :
    x.mapError f = .error e' ↔ ∃ e, x = .error e ∧ e' = f e
```

`Except.pmap` (definition, [line 49](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L49))

> Map a function over an `Except` value, using a proof that the value is `.ok`.

```lean
def pmap {ε : Type u} {α β : Type v} (x : Except ε α) (f : (a : α) → x = .ok a → β) : Except ε β
```

`Except.pmap_error` (theorem, [line 54](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L54))

```lean
theorem pmap_error {ε : Type u} {α β : Type v} (e : ε)
    (f : (a : α) → Except.error e = Except.ok a → β) :
    Except.pmap (.error e) f = .error e
```

`Except.pmap_ok` (theorem, [line 58](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L58))

```lean
theorem pmap_ok {ε : Type u} {α β : Type v} (a : α)
    (f : (a' : α) → (.ok a : Except ε α) = .ok a' → β) :
    Except.pmap (.ok a) f = .ok (f a rfl)
```

`Except.pmap_id` (theorem, [line 62](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L62))

```lean
theorem pmap_id {ε : Type u} {α : Type v} (x : Except ε α) :
    x.pmap (fun a _ => a) = x
```

`Except.map_pmap` (theorem, [line 65](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L65))

```lean
theorem map_pmap (g : β → γ) (x : Except ε α) (f : (a : α) → x = .ok a → β) :
    g <$> x.pmap f = x.pmap fun a h => g (f a h)
```

`ExceptT.mk_run` (theorem, [line 75](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L75))

```lean
theorem mk_run (x : ExceptT ε m α) : ExceptT.mk (ExceptT.run x) = x
```

`ExceptT.map_mk` (theorem, [line 78](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean#L78))

```lean
theorem map_mk [Monad m] [LawfulMonad m] (f : α → β) (x : m (Except ε α)) :
    f <$> ExceptT.mk x = ExceptT.mk ((f <$> · ) <$> x)
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Except.lean at 647da92a](https://github.com/leanprover-community/batteries/blob/647da92a5d4481809bf0f1d3fbe6165a219efbe2/Batteries/Data/Except.lean)
- [Declaration ledger](../../../../sources/batteries/Batteries.Data.Except.json)
