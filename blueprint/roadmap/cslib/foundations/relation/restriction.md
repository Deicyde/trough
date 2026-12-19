---
catalog: module
lean: Set.refl_iff_reflOn, Set.symm_iff_symmOn, Set.ReflOn.of_dom, Set.ReflOn.of_cod, Set.SymmOn.of_dom, Set.SymmOn.of_cod
statement: formalized
proof: formalized
---

# Relations: Properties on set restrictions

`Cslib.Foundations.Relation.Restriction`, in [Cslib/Foundations/Relation/Restriction.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean), by Chris Henson.

> ## References
>
> * [*Simple Laws about Nonprominent Properties of Binary Relations*][Burghardt2018]

`Set.refl_iff_reflOn` (theorem, [line 30](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean#L30))

```lean
theorem refl_iff_reflOn : Std.Refl (α := s) r ↔ s.ReflOn r
```

`Set.symm_iff_symmOn` (theorem, [line 36](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean#L36))

```lean
theorem symm_iff_symmOn : Std.Symm (α := s) r ↔ s.SymmOn r
```

`Set.ReflOn.of_dom` (theorem, [line 43](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean#L43))

```lean
theorem ReflOn.of_dom {r} : (dom r).ReflOn r → r a b → r a a
```

`Set.ReflOn.of_cod` (theorem, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean#L46))

```lean
theorem ReflOn.of_cod {r} : (cod r).ReflOn r → r a b → r b b
```

`Set.SymmOn.of_dom` (theorem, [line 49](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean#L49))

```lean
theorem SymmOn.of_dom {r} : (dom r).SymmOn r → r a b → r b c → r b a
```

`Set.SymmOn.of_cod` (theorem, [line 52](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean#L52))

```lean
theorem SymmOn.of_cod {r} : (cod r).SymmOn r → r a b → r c a → r b a
```

## Depends on

- [Relations: Definitions](defs.md)

## Proof depends on

- [Relations: Domain and Codomain](domain.md)

## Sources

- [Cslib/Foundations/Relation/Restriction.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Restriction.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Relation.Restriction.json)
