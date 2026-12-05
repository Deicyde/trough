---
catalog: module
lean: Cslib.RelationAlgebra.IntegralAtom.memCycles, Cslib.RelationAlgebra.IntegralAtom.memCycles_iff, Cslib.RelationAlgebra.IntegralAtom.checkAssoc, Cslib.RelationAlgebra.IntegralAtom.checkAssoc_iff, Cslib.RelationAlgebra.IntegralAtom.IntegralCyclesConfig
statement: formalized
proof: formalized
---

# Constructing integral atom structures from cycles

`Cslib.Foundations.RelationAlgebra.IntegralCycles`, in [Cslib/Foundations/RelationAlgebra/IntegralCycles.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean), by Chris Henson.

> This module provides the `integral_cycles%` term elaborator, which allows
> constructing a finite integral relation algebra from its diversity cycles using
> the ordinary notation found in the literature.

`Cslib.RelationAlgebra.IntegralAtom.memCycles` (definition, [line 30](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean#L30))

> Test identity cycles directly to avoid some generator searches.

```lean
def memCycles (g : Finset (Cycle α β)) (r u t : IntegralAtom α β) : Bool
```

`Cslib.RelationAlgebra.IntegralAtom.memCycles_iff` (theorem, [line 38](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean#L38))

```lean
theorem memCycles_iff {g : Finset (Cycle α β)} :
    memCycles g r u t = true ↔ CycleClosure (g : Set (Cycle α β)) (r, u, t)
```

`Cslib.RelationAlgebra.IntegralAtom.checkAssoc` (definition, [line 53](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean#L53))

> A slightly optimized check for cycle associativity.

```lean
def checkAssoc (g : Finset (Cycle α β)) : Bool
```

`Cslib.RelationAlgebra.IntegralAtom.checkAssoc_iff` (theorem, [line 68](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean#L68))

```lean
theorem checkAssoc_iff {g : Finset (Cycle α β)} :
    checkAssoc g = true ↔ LawfulAtomStructure (ofCycles (g : Set (Cycle α β)))
```

`Cslib.RelationAlgebra.IntegralAtom.IntegralCyclesConfig` (structure, [line 93](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean#L93))

> Options for `integral_cycles%`.

```lean
structure IntegralCyclesConfig where
  /-- Names of symmetric diversity atoms. -/
  symm : Array Ident := #[]
  /-- Names of one representative from each pair of nonsymmetric atoms. -/
  nsymm : Array Ident := #[]
```

## Depends on

- [Integral atom structures](integralatomstructure.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/IntegralCycles.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/RelationAlgebra/IntegralCycles.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.IntegralCycles.json)
