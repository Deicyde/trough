---
catalog: module
lean: WithBot.himp, WithBot.bot_himp, WithBot.coe_himp_bot, WithBot.coe_himp, WithBot.heytingAlgebra, WithTop.coheytingAlgebra, WithBot.compl_coe
statement: formalized
proof: formalized
---

# Utilities for Heyting algebras

`Cslib.Foundations.Order.Heyting`, in [Cslib/Foundations/Order/Heyting.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean), by Thomas Waring.

`WithBot.himp` (abbreviation, [line 22](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L22))

> Heyting implication for `WithBot α`. Not an instance to avoid diamonds arising from
> `LinearOrder.toBiheytingAlgebra`.

```lean
protected abbrev himp (α : Type*) [HImp α] [Top α] : HImp (WithBot α)
```

`WithBot.bot_himp` (lemma, [line 26](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L26))

```lean
lemma bot_himp {α : Type*} [HImp α] [Top α] (a : WithBot α) :
  letI := WithBot.himp α; ⊥ ⇨ a = ⊤
```

`WithBot.coe_himp_bot` (lemma, [line 30](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L30))

```lean
lemma coe_himp_bot {α : Type*} [HImp α] [Top α] (a : α) :
  letI := WithBot.himp α; (a : WithBot α) ⇨ ⊥ = ⊥
```

`WithBot.coe_himp` (lemma, [line 34](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L34))

```lean
lemma coe_himp {α : Type*} [HImp α] [Top α] (a b : α) :
  letI := WithBot.himp α; ↑(a ⇨ b : α) = (a : WithBot α) ⇨ b
```

`WithBot.heytingAlgebra` (abbreviation, [line 39](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L39))

> Heyting algebra structure on `WithBot α`. Not an instance to avoid diamonds arising from
> `LinearOrder.toBiheytingAlgebra`.

```lean
protected abbrev heytingAlgebra (α : Type*) [GeneralizedHeytingAlgebra α] :
    HeytingAlgebra (WithBot α)
```

`WithTop.coheytingAlgebra` (abbreviation, [line 58](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L58))

> Coheyting algebra structure on `WithTop α`. Not an instance to avoid diamonds arising from
> `LinearOrder.toBiheytingAlgebra`.

```lean
protected abbrev _root_.WithTop.coheytingAlgebra (α : Type*) [GeneralizedCoheytingAlgebra α] :
    CoheytingAlgebra (WithTop α)
```

`WithBot.compl_coe` (lemma, [line 75](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean#L75))

```lean
lemma compl_coe {α : Type*} [GeneralizedHeytingAlgebra α] (a : α) :
  letI := WithBot.heytingAlgebra α; (a : WithBot α)ᶜ = ⊥
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Order/Heyting.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Order/Heyting.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Order.Heyting.json)
