---
catalog: module
lean: Relation.preserves_reflGen_iff, Relation.preserves_transGen_iff, Relation.preserves_reflTransGen_iff
statement: formalized
proof: formalized
---

# Relations: preservation of properties

`Cslib.Foundations.Relation.Preserves`, in [Cslib/Foundations/Relation/Preserves.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Preserves.lean), by Fabrizio Montesi.

`Relation.preserves_reflGen_iff` (theorem, [line 21](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Preserves.lean#L21))

> A predicate preserved by a relation is also preserved by its reflexive closure.

```lean
theorem preserves_reflGen_iff : Preserves (ReflGen r) P  ↔ Preserves r P
```

`Relation.preserves_transGen_iff` (theorem, [line 25](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Preserves.lean#L25))

> A predicate preserved by a relation is also preserved by its transitive closure.

```lean
theorem preserves_transGen_iff : Preserves (TransGen r) P ↔ Preserves r P
```

`Relation.preserves_reflTransGen_iff` (theorem, [line 34](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Preserves.lean#L34))

> A predicate is preserved by a relation iff it is preserves by its reflexive and transitive
> closure.

```lean
theorem preserves_reflTransGen_iff : Preserves (ReflTransGen r) P ↔ Preserves r P
```

## Depends on

- [Relations: Definitions](defs.md)

## Sources

- [Cslib/Foundations/Relation/Preserves.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Relation/Preserves.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Relation.Preserves.json)
