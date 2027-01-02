---
catalog: module
lean: Function.id_def, heq_iff_eq, eq_rec_constant, congrArg₂, congrFun₂, congrFun₃, funext₂, funext₃, Eq.congr, Eq.congr_left, Eq.congr_right, congr_arg, congr_arg₂, congr_fun, congr_fun₂, congr_fun₃, heq_of_cast_eq, cast_eq_iff_heq, eqRec_eq_cast, eqRec_heq_self, eqRec_heq_iff_heq, heq_eqRec_iff_heq, not_nonempty_empty, not_nonempty_pempty, subsingleton_of_forall_eq, subsingleton_iff_forall_eq, congr_eqRec
statement: formalized
proof: formalized
---

# Basic logic lemmas

`Batteries.Logic`, in [Batteries/Logic.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean), by Leonardo de Moura, Jeremy Avigad, Floris van Doorn, Mario Carneiro.

> ## id

`Function.id_def` (theorem, [line 21](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L21))

```lean
theorem Function.id_def : @id α = fun x => x
```

> ## decidable

> ## classical logic

> ## equality

`heq_iff_eq` (theorem, [line 37](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L37))

```lean
theorem heq_iff_eq {a b : α} : a ≍ b ↔ a = b
```

`eq_rec_constant` (theorem, [line 39](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L39))

```lean
theorem eq_rec_constant {α : Sort _} {a a' : α} {β : Sort _} (y : β) (h : a = a') :
    (@Eq.rec α a (fun _ _ => β) y a' h) = y
```

`congrArg₂` (theorem, [line 42](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L42))

```lean
theorem congrArg₂ (f : α → β → γ) {x x' : α} {y y' : β}
    (hx : x = x') (hy : y = y') : f x y = f x' y'
```

`congrFun₂` (theorem, [line 45](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L45))

```lean
theorem congrFun₂ {β : α → Sort _} {γ : ∀ a, β a → Sort _}
    {f g : ∀ a b, γ a b} (h : f = g) (a : α) (b : β a) :
    f a b = g a b
```

`congrFun₃` (theorem, [line 50](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L50))

```lean
theorem congrFun₃ {β : α → Sort _} {γ : ∀ a, β a → Sort _} {δ : ∀ a b, γ a b → Sort _}
      {f g : ∀ a b c, δ a b c} (h : f = g) (a : α) (b : β a) (c : γ a b) :
    f a b c = g a b c
```

`funext₂` (theorem, [line 55](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L55))

```lean
theorem funext₂ {β : α → Sort _} {γ : ∀ a, β a → Sort _}
    {f g : ∀ a b, γ a b} (h : ∀ a b, f a b = g a b) : f = g
```

`funext₃` (theorem, [line 59](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L59))

```lean
theorem funext₃ {β : α → Sort _} {γ : ∀ a, β a → Sort _} {δ : ∀ a b, γ a b → Sort _}
    {f g : ∀ a b c, δ a b c} (h : ∀ a b c, f a b c = g a b c) : f = g
```

`Eq.congr` (theorem, [line 63](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L63))

```lean
protected theorem Eq.congr (h₁ : x₁ = y₁) (h₂ : x₂ = y₂) : x₁ = x₂ ↔ y₁ = y₂
```

`Eq.congr_left` (theorem, [line 66](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L66))

```lean
theorem Eq.congr_left {x y z : α} (h : x = y) : x = z ↔ y = z
```

`Eq.congr_right` (theorem, [line 68](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L68))

```lean
theorem Eq.congr_right {x y z : α} (h : x = y) : z = x ↔ z = y
```

`congr_arg` (alias, [line 70](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L70))

```lean
alias congr_arg
```

`congr_arg₂` (alias, [line 71](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L71))

```lean
alias congr_arg₂
```

`congr_fun` (alias, [line 72](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L72))

```lean
alias congr_fun
```

`congr_fun₂` (alias, [line 73](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L73))

```lean
alias congr_fun₂
```

`congr_fun₃` (alias, [line 74](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L74))

```lean
alias congr_fun₃
```

`heq_of_cast_eq` (theorem, [line 76](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L76))

```lean
theorem heq_of_cast_eq : ∀ (e : α = β) (_ : cast e a = a'), a ≍ a'
```

`cast_eq_iff_heq` (theorem, [line 79](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L79))

```lean
theorem cast_eq_iff_heq : cast e a = a' ↔ a ≍ a'
```

`eqRec_eq_cast` (theorem, [line 82](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L82))

```lean
theorem eqRec_eq_cast {α : Sort _} {a : α} {motive : (a' : α) → a = a' → Sort _}
    (x : motive a rfl) {a' : α} (e : a = a') :
    @Eq.rec α a motive x a' e = cast (e ▸ rfl) x
```

`eqRec_heq_self` (theorem, [line 88](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L88))

```lean
theorem eqRec_heq_self {α : Sort _} {a : α} {motive : (a' : α) → a = a' → Sort _}
    (x : motive a rfl) {a' : α} (e : a = a') : @Eq.rec α a motive x a' e ≍ x
```

`eqRec_heq_iff_heq` (theorem, [line 93](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L93))

```lean
theorem eqRec_heq_iff_heq {α : Sort _} {a : α} {motive : (a' : α) → a = a' → Sort _}
    {x : motive a rfl} {a' : α} {e : a = a'} {β : Sort _} {y : β} :
    @Eq.rec α a motive x a' e ≍ y ↔ x ≍ y
```

`heq_eqRec_iff_heq` (theorem, [line 100](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L100))

```lean
theorem heq_eqRec_iff_heq {α : Sort _} {a : α} {motive : (a' : α) → a = a' → Sort _}
    {x : motive a rfl} {a' : α} {e : a = a'} {β : Sort _} {y : β} :
    y ≍ @Eq.rec α a motive x a' e ↔ y ≍ x
```

> ## miscellaneous

`not_nonempty_empty` (theorem, [line 107](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L107))

```lean
theorem not_nonempty_empty  : ¬Nonempty Empty
```

`not_nonempty_pempty` (theorem, [line 108](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L108))

```lean
theorem not_nonempty_pempty : ¬Nonempty PEmpty
```

`subsingleton_of_forall_eq` (theorem, [line 117](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L117))

> If all points are equal to a given point `x`, then `α` is a subsingleton.

```lean
theorem subsingleton_of_forall_eq (x : α) (h : ∀ y, y = x) : Subsingleton α
```

`subsingleton_iff_forall_eq` (theorem, [line 120](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L120))

```lean
theorem subsingleton_iff_forall_eq (x : α) : Subsingleton α ↔ ∀ y, y = x
```

`congr_eqRec` (theorem, [line 123](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean#L123))

```lean
theorem congr_eqRec {β : α → Sort _} (f : (x : α) → β x → γ) (h : x = x') (y : β x) :
  f x' (Eq.rec y h) = f x y
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Logic.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Logic.lean)
- [Declaration ledger](../../sources/batteries/Batteries.Logic.json)
