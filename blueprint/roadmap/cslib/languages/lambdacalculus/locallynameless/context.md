---
catalog: module
lean: Cslib.LambdaCalculus.LocallyNameless.Context, Cslib.LambdaCalculus.LocallyNameless.Context.dom, Cslib.LambdaCalculus.LocallyNameless.Context.haswellformed_def, Cslib.LambdaCalculus.LocallyNameless.Context.mapVal, Cslib.LambdaCalculus.LocallyNameless.Context.mapVal_keys, Cslib.LambdaCalculus.LocallyNameless.Context.mapVal_mem
statement: formalized
proof: formalized
---

# λ-calculus (Context)

`Cslib.Languages.LambdaCalculus.LocallyNameless.Context`, in [Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean), by Chris Henson.

> Contexts as pairs of free variables and types.

`Cslib.LambdaCalculus.LocallyNameless.Context` (abbreviation, [line 31](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean#L31))

> A typing context is a list of free variables and corresponding types.

```lean
abbrev Context (α : Type u) (β : Type v)
```

`Cslib.LambdaCalculus.LocallyNameless.Context.dom` (definition, [line 56](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean#L56))

> The domain of a context is the finite set of free variables it uses.

```lean
def dom (Γ : Context α β) : Finset α
```

`Cslib.LambdaCalculus.LocallyNameless.Context.haswellformed_def` (theorem, [line 63](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean#L63))

```lean
theorem haswellformed_def (Γ : Context α β) : Γ✓ = Γ.NodupKeys
```

`Cslib.LambdaCalculus.LocallyNameless.Context.mapVal` (definition, [line 69](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean#L69))

> A mapping of values within a context.

```lean
def mapVal (f : β → β) (Γ : Context α β) : Context α β
```

`Cslib.LambdaCalculus.LocallyNameless.Context.mapVal_keys` (lemma, [line 75](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean#L75))

> A mapping of values preserves keys.

```lean
lemma mapVal_keys (f : β → β) : Γ.keys = (Γ.mapVal f).keys
```

`Cslib.LambdaCalculus.LocallyNameless.Context.mapVal_mem` (lemma, [line 79](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean#L79))

> A mapping of values maps lookups.

```lean
lemma mapVal_mem {x : α} {σ : β} (mem : σ ∈ Γ.dlookup x) (f : β → β) :
    f σ ∈ (Γ.mapVal f).dlookup x
```

## Depends on

- [HasWellFormed](../../../foundations/syntax/haswellformed.md)

## Sources

- [Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Context.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.LocallyNameless.Context.json)
