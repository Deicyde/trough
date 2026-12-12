---
catalog: module
lean: Cslib.FinFun, Cslib.FinFun.fromFun, Cslib.FinFun.instFunLike, Cslib.FinFun.coe_fn, Cslib.FinFun.coe_eq_fn, Cslib.FinFun.ext, Cslib.FinFun.mem_support_not_zero, Cslib.FinFun.not_mem_support_zero, Cslib.FinFun.eq_fields_eq, Cslib.FinFun.fn_eq_eq, Cslib.FinFun.congrFinFun, Cslib.FinFun.fromFun_eq, Cslib.FinFun.fromFun_fn, Cslib.FinFun.fromFun_support, Cslib.FinFun.fromFun_idem, Cslib.FinFun.coe_fromFun_id, Cslib.FinFun.fromFun_inter, Cslib.FinFun.fromFun_comm, Cslib.FinFun.instDecidableEq
statement: formalized
proof: formalized
---

# Finite functions

`Cslib.Foundations.Data.FinFun.Basic`, in [Cslib/Foundations/Data/FinFun/Basic.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean), by Fabrizio Montesi, Xueying Qin.

> Given types `α` and `β`, and assuming that `β` has a `Zero` element,
> a `FinFun α β` is a function from `α` to `β` where only a finite number of elements
> in `α` are mapped to non-zero elements.

`Cslib.FinFun` (structure, [line 25](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L25))

> A `FinFun` is a function `fn` with a finite `support`.
>
> This is similar to `Finsupp` in Mathlib, but definitions are computable.

```lean
structure FinFun (α β : Type*) [Zero β] where
  /-- The underlying function. -/
  fn : α → β
  /-- The finite support of the function. -/
  support : Finset α
  /-- Proof that `support` is the support of the underlying function. -/
  mem_support_fn {a : α} : a ∈ support ↔ fn a ≠ 0
```

`Cslib.FinFun.fromFun` (definition, [line 43](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L43))

> Constructs a `FinFun` by restricting a function to a given support, filtering out all elements
> of the support that are mapped to 0.

```lean
def fromFun {α β : Type*} [Zero β] [DecidableEq α]
  [∀ y : β, Decidable (y = 0)] (fn : α → β) (support : Finset α) : α →₀ β
```

`Cslib.FinFun.instFunLike` (instance, [line 52](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L52))

```lean
instance instFunLike [Zero β] : FunLike (α →₀ β) α β
```

`Cslib.FinFun.coe_fn` (theorem, [line 59](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L59))

```lean
theorem coe_fn [Zero β] {f : α →₀ β} : (f : α → β) = f.fn
```

`Cslib.FinFun.coe_eq_fn` (theorem, [line 62](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L62))

```lean
theorem coe_eq_fn [Zero β] {f : α →₀ β} : f a = f.fn a
```

`Cslib.FinFun.ext` (theorem, [line 67](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L67))

> Extensional equality for `FinFun`.

```lean
theorem ext [Zero β] {f g : α →₀ β} (h : ∀ (a : α), f a = g a) : f = g
```

`Cslib.FinFun.mem_support_not_zero` (theorem, [line 71](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L71))

```lean
theorem mem_support_not_zero [Zero β] {f : α →₀ β} : a ∈ f.support ↔ f a ≠ 0
```

`Cslib.FinFun.not_mem_support_zero` (theorem, [line 75](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L75))

```lean
theorem not_mem_support_zero [Zero β] {f : α →₀ β} : a ∉ f.support ↔ f a = 0
```

`Cslib.FinFun.eq_fields_eq` (theorem, [line 80](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L80))

> If two `FinFun`s are equal, their underlying functions and supports are equal.

```lean
theorem eq_fields_eq [Zero β] {f g : α →₀ β} : f = g → f.fn = g.fn ∧ f.support = g.support
```

`Cslib.FinFun.fn_eq_eq` (theorem, [line 86](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L86))

> If two functions are equal, two `FinFun`s respectively using them as underlying functions
> are equal.

```lean
theorem fn_eq_eq [Zero β] {f g : α →₀ β} (h : f.fn = g.fn) : f = g
```

`Cslib.FinFun.congrFinFun` (theorem, [line 90](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L90))

```lean
theorem congrFinFun [Zero β] {f g : α →₀ β} (h : f = g) (a : α) : f a = g a
```

`Cslib.FinFun.fromFun_eq` (theorem, [line 93](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L93))

```lean
theorem fromFun_eq [Zero β] [DecidableEq α] [∀ y : β, Decidable (y = 0)]
    (f : α → β) (support : Finset α) (h : ∀ a, a ∉ support → f a = 0) :
    (f ↾₀ support) = f
```

`Cslib.FinFun.fromFun_fn` (theorem, [line 98](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L98))

```lean
theorem fromFun_fn [Zero β] [DecidableEq α] [∀ y : β, Decidable (y = 0)]
    (f : α → β) (support : Finset α) :
    (f ↾₀ support).fn = (fun a => if a ∈ support then f a else 0)
```

`Cslib.FinFun.fromFun_support` (theorem, [line 104](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L104))

```lean
theorem fromFun_support [Zero β] [DecidableEq α] [∀ y : β, Decidable (y = 0)]
    (f : α → β) (support : Finset α) :
    (f ↾₀ support).support = support.filter (f · ≠ 0)
```

`Cslib.FinFun.fromFun_idem` (theorem, [line 111](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L111))

> Restricting a function twice to the same support is idempotent.

```lean
theorem fromFun_idem [Zero β] [DecidableEq α]
    [∀ y : β, Decidable (y = 0)] {f : α → β} {support : Finset α} :
    (f ↾₀ support) ↾₀ support = f ↾₀ support
```

`Cslib.FinFun.coe_fromFun_id` (theorem, [line 117](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L117))

> Restricting a `FinFun` to its own support is the identity.

```lean
theorem coe_fromFun_id [Zero β] [DecidableEq α] [∀ y : β, Decidable (y = 0)] {f : α →₀ β} :
    (f ↾₀ f.support) = f
```

`Cslib.FinFun.fromFun_inter` (theorem, [line 122](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L122))

> Restricting a function twice to two supports is equal to restricting to their intersection.

```lean
theorem fromFun_inter [Zero β] [DecidableEq α]
    [∀ y : β, Decidable (y = 0)] {f : α → β} {support1 support2 : Finset α} :
    (f ↾₀ support1) ↾₀ support2 = f ↾₀ (support1 ∩ support2)
```

`Cslib.FinFun.fromFun_comm` (theorem, [line 128](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L128))

> Restricting a function is commutative.

```lean
theorem fromFun_comm [Zero β] [DecidableEq α]
    [∀ y : β, Decidable (y = 0)] {f : α → β} {support1 support2 : Finset α} :
    (f ↾₀ support1) ↾₀ support2 = (f ↾₀ support2) ↾₀ support1
```

`Cslib.FinFun.instDecidableEq` (instance, [line 134](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean#L134))

> Decidable equality

```lean
instance instDecidableEq [Zero β] [DecidableEq α] [DecidableEq β] : DecidableEq (α →₀ β)
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Data/FinFun/Basic.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/FinFun/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Data.FinFun.Basic.json)
