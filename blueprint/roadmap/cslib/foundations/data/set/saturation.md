---
catalog: module
lean: Set.Saturates, Set.saturates_compl, Set.saturates_eq_biUnion
statement: formalized
proof: formalized
---

# Saturation

`Cslib.Foundations.Data.Set.Saturation`, in [Cslib/Foundations/Data/Set/Saturation.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/Set/Saturation.lean), by Ching-Tsun Chou.

`Set.Saturates` (definition, [line 24](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/Set/Saturation.lean#L24))

> `f : ι → Set α` saturates `s : Set α` iff `f i` is a subset of `s`
> whenever `f i` and `s` has any intersection at all.

```lean
def Saturates (f : ι → Set α) (s : Set α) : Prop
```

`Set.saturates_compl` (theorem, [line 31](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/Set/Saturation.lean#L31))

> If `f` saturates `s`, then `f` saturates its complement `sᶜ` as well.

```lean
theorem saturates_compl (hs : Saturates f s) : Saturates f sᶜ
```

`Set.saturates_eq_biUnion` (theorem, [line 37](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/Set/Saturation.lean#L37))

> If `f` is a cover and saturates `s`, then `s` is the union of all `f i` that intersects `s`.

```lean
theorem saturates_eq_biUnion (hs : Saturates f s) (hc : ⋃ i, f i = univ) :
    s = ⋃ i ∈ {i | (f i ∩ s).Nonempty}, f i
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Data/Set/Saturation.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/Set/Saturation.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Data.Set.Saturation.json)
