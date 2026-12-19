---
catalog: module
lean: Equiv, Equiv.Perm, Equiv.invFun_toFun, Equiv.toFun_invFun, Equiv.invFun_comp_toFun, Equiv.toFun_comp_invFun, Equiv.invFun_eq_of_toFun_eq, Equiv.toFun_injective, Equiv.ext_toFun, Equiv.toFun_inj, Equiv.injective_toFun, Equiv.surjective_toFun, Equiv.toFun_eq_iff_eq_invFun, Equiv.invFun_eq_iff_eq_toFun, Equiv.refl, Equiv.inhabited', Equiv.symm, Equiv.trans, Equiv.trans_def, Equiv.refl_toFun, Equiv.refl_invFun, Equiv.symm_toFun, Equiv.symm_invFun, Equiv.trans_toFun, Equiv.trans_invFun, Equiv.symm_mk, Equiv.symm_symm, Equiv.refl_symm, Equiv.symm_trans, Equiv.trans_refl, Equiv.refl_trans, Equiv.symm_trans_self, Equiv.self_trans_symm, Equiv.trans_assoc, Equiv.cast, Equiv.cast_toFun, Equiv.cast_symm, Equiv.cast_refl, Equiv.cast_trans
statement: formalized
proof: formalized
---

# Equivalences

`Batteries.Logic.Equiv`, in [Batteries/Logic/Equiv.lean](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean), by Leonardo de Moura, Mario Carneiro, François G. Dorais.

> `Equiv α β`, written `α ≃ β`, is a function `α → β` bundled with a two-sided inverse.
>
> The definition matches Mathlib's `Equiv`, field for field, so that the two libraries share one
> type. Batteries provides no coercion to functions: the maps are `e.toFun` and `e.invFun`, and the
> lemmas below are stated in terms of these projections. Mathlib adds the coercion through
> `EquivLike` and its own simp normal form on top of this file.
>
> The API covers the groupoid operations `Equiv.refl`, `Equiv.symm` and `Equiv.trans`, and their
> laws.

`Equiv` (structure, [line 27](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L27))

> `α ≃ β` is the type of functions from `α → β` with a two-sided inverse.

```lean
public structure Equiv (α β : Sort _) where
  /-- The forward map of an equivalence. -/
  protected toFun : α → β
  /-- The backward map of an equivalence. -/
  protected invFun : β → α
  /-- The backward map is a left inverse of the forward map. -/
  protected left_inv : LeftInverse invFun toFun := by intro; first | rfl | ext <;> rfl
  /-- The backward map is a right inverse of the forward map. -/
  protected right_inv : RightInverse invFun toFun := by intro; first | rfl | ext <;> rfl
```

`Equiv.Perm` (abbreviation, [line 43](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L43))

> `Perm α` is the type of bijections from `α` to itself.

```lean
public abbrev Perm (α : Sort _)
```

> ## Projections

`Equiv.invFun_toFun` (theorem, [line 47](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L47))

```lean
public theorem invFun_toFun (e : α ≃ β) (x : α) : e.invFun (e.toFun x) = x
```

`Equiv.toFun_invFun` (theorem, [line 50](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L50))

```lean
public theorem toFun_invFun (e : α ≃ β) (y : β) : e.toFun (e.invFun y) = y
```

`Equiv.invFun_comp_toFun` (theorem, [line 53](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L53))

```lean
public theorem invFun_comp_toFun (e : α ≃ β) : e.invFun ∘ e.toFun = id
```

`Equiv.toFun_comp_invFun` (theorem, [line 56](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L56))

```lean
public theorem toFun_comp_invFun (e : α ≃ β) : e.toFun ∘ e.invFun = id
```

`Equiv.invFun_eq_of_toFun_eq` (theorem, [line 59](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L59))

```lean
public theorem invFun_eq_of_toFun_eq {e₁ e₂ : α ≃ β} (h : e₁.toFun = e₂.toFun) :
    e₁.invFun = e₂.invFun
```

`Equiv.toFun_injective` (theorem, [line 65](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L65))

> An equivalence is determined by its forward map.

```lean
public theorem toFun_injective : Injective (Equiv.toFun : (α ≃ β) → α → β)
```

`Equiv.ext_toFun` (theorem, [line 70](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L70))

```lean
public theorem ext_toFun {e₁ e₂ : α ≃ β} (h : ∀ x, e₁.toFun x = e₂.toFun x) :
    e₁ = e₂
```

`Equiv.toFun_inj` (theorem, [line 74](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L74))

```lean
public theorem toFun_inj {e₁ e₂ : α ≃ β} : e₁.toFun = e₂.toFun ↔ e₁ = e₂
```

`Equiv.injective_toFun` (theorem, [line 77](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L77))

```lean
public theorem injective_toFun (e : α ≃ β) : Injective e.toFun
```

`Equiv.surjective_toFun` (theorem, [line 80](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L80))

```lean
public theorem surjective_toFun (e : α ≃ β) : Surjective e.toFun
```

`Equiv.toFun_eq_iff_eq_invFun` (theorem, [line 83](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L83))

```lean
public theorem toFun_eq_iff_eq_invFun (e : α ≃ β) {x : α} {y : β} :
    e.toFun x = y ↔ x = e.invFun y
```

`Equiv.invFun_eq_iff_eq_toFun` (theorem, [line 87](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L87))

```lean
public theorem invFun_eq_iff_eq_toFun (e : α ≃ β) {x : α} {y : β} :
    e.invFun y = x ↔ y = e.toFun x
```

> ## Groupoid operations

`Equiv.refl` (definition, [line 94](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L94))

> Any type is equivalent to itself.

```lean
public protected def refl (α : Sort _) : α ≃ α
```

`Equiv.inhabited'` (instance, [line 97](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L97))

```lean
public instance inhabited' : Inhabited (α ≃ α)
```

`Equiv.symm` (definition, [line 101](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L101))

> Inverse of an equivalence `e : α ≃ β`.

```lean
public protected def symm (e : α ≃ β) : β ≃ α
```

`Equiv.trans` (definition, [line 106](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L106))

> Composition of equivalences `e₁ : α ≃ β` and `e₂ : β ≃ γ`.

```lean
public protected def trans (e₁ : α ≃ β) (e₂ : β ≃ γ) : α ≃ γ
```

`Equiv.trans_def` (theorem, [line 114](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L114))

```lean
public theorem trans_def (e₁ : α ≃ β) (e₂ : β ≃ γ) :
    Trans.trans e₁ e₂ = e₁.trans e₂
```

`Equiv.refl_toFun` (theorem, [line 117](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L117))

```lean
public theorem refl_toFun (x : α) : (Equiv.refl α).toFun x = x
```

`Equiv.refl_invFun` (theorem, [line 119](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L119))

```lean
public theorem refl_invFun (x : α) : (Equiv.refl α).invFun x = x
```

`Equiv.symm_toFun` (theorem, [line 121](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L121))

```lean
public theorem symm_toFun (e : α ≃ β) : e.symm.toFun = e.invFun
```

`Equiv.symm_invFun` (theorem, [line 123](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L123))

```lean
public theorem symm_invFun (e : α ≃ β) : e.symm.invFun = e.toFun
```

`Equiv.trans_toFun` (theorem, [line 125](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L125))

```lean
public theorem trans_toFun (e₁ : α ≃ β) (e₂ : β ≃ γ) (x : α) :
    (e₁.trans e₂).toFun x = e₂.toFun (e₁.toFun x)
```

`Equiv.trans_invFun` (theorem, [line 128](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L128))

```lean
public theorem trans_invFun (e₁ : α ≃ β) (e₂ : β ≃ γ) (z : γ) :
    (e₁.trans e₂).invFun z = e₁.invFun (e₂.invFun z)
```

`Equiv.symm_mk` (theorem, [line 131](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L131))

```lean
public theorem symm_mk (f : α → β) (g hl hr) : (mk f g hl hr).symm = mk g f hr hl
```

> ## Groupoid laws

`Equiv.symm_symm` (theorem, [line 135](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L135))

```lean
public theorem symm_symm (e : α ≃ β) : e.symm.symm = e
```

`Equiv.refl_symm` (theorem, [line 137](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L137))

```lean
public theorem refl_symm : (Equiv.refl α).symm = Equiv.refl α
```

`Equiv.symm_trans` (theorem, [line 139](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L139))

```lean
public theorem symm_trans (e₁ : α ≃ β) (e₂ : β ≃ γ) :
    (e₁.trans e₂).symm = e₂.symm.trans e₁.symm
```

`Equiv.trans_refl` (theorem, [line 142](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L142))

```lean
public theorem trans_refl (e : α ≃ β) : e.trans (Equiv.refl β) = e
```

`Equiv.refl_trans` (theorem, [line 144](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L144))

```lean
public theorem refl_trans (e : α ≃ β) : (Equiv.refl α).trans e = e
```

`Equiv.symm_trans_self` (theorem, [line 146](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L146))

```lean
public theorem symm_trans_self (e : α ≃ β) : e.symm.trans e = Equiv.refl β
```

`Equiv.self_trans_symm` (theorem, [line 149](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L149))

```lean
public theorem self_trans_symm (e : α ≃ β) : e.trans e.symm = Equiv.refl α
```

`Equiv.trans_assoc` (theorem, [line 152](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L152))

```lean
public theorem trans_assoc (e₁ : α ≃ β) (e₂ : β ≃ γ) (e₃ : γ ≃ δ) :
    (e₁.trans e₂).trans e₃ = e₁.trans (e₂.trans e₃)
```

> ## Casts

`Equiv.cast` (definition, [line 158](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L158))

> Equivalence between equal types.

```lean
public protected def cast {α β : Sort _} (h : α = β) : α ≃ β
```

`Equiv.cast_toFun` (theorem, [line 164](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L164))

```lean
public theorem cast_toFun {α β : Sort _} (h : α = β) (x : α) :
    (Equiv.cast h).toFun x = cast h x
```

`Equiv.cast_symm` (theorem, [line 167](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L167))

```lean
public theorem cast_symm {α β : Sort _} (h : α = β) :
    Equiv.cast h.symm = (Equiv.cast h).symm
```

`Equiv.cast_refl` (theorem, [line 170](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L170))

```lean
public theorem cast_refl {α : Sort _} (h : α = α := rfl) :
    Equiv.cast h = Equiv.refl α
```

`Equiv.cast_trans` (theorem, [line 173](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean#L173))

```lean
public theorem cast_trans {α β γ : Sort _} (h₁ : α = β) (h₂ : β = γ) :
    Equiv.cast (h₁.trans h₂) = (Equiv.cast h₁).trans (Equiv.cast h₂)
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Logic/Equiv.lean at 208461cb](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Logic/Equiv.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Logic.Equiv.json)
