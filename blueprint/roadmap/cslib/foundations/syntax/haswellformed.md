---
catalog: module
lean: Cslib.HasWellFormed
statement: formalized
proof: formalized
---

# HasWellFormed

`Cslib.Foundations.Syntax.HasWellFormed`, in [Cslib/Foundations/Syntax/HasWellFormed.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Syntax/HasWellFormed.lean), by Fabrizio Montesi.

> Notation typeclass for well-formedness.

`Cslib.HasWellFormed` (class, [line 18](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Syntax/HasWellFormed.lean#L18))

> Typeclass for types equipped with a well-formedness predicate.

```lean
class HasWellFormed (α : Type u) where
  /-- Establishes whether `x` is well-formed. -/
  wf (x : α) : Prop
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Syntax/HasWellFormed.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Syntax/HasWellFormed.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Syntax.HasWellFormed.json)
