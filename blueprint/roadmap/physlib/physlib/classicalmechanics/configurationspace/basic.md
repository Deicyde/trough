---
declaration: module
origin: cited
lean: ClassicalMechanics.ConfigurationSpace
statement: formalized
proof: formalized
---

# Configuration spaces

The module `Physlib.ClassicalMechanics.ConfigurationSpace.Basic`, [Physlib/ClassicalMechanics/ConfigurationSpace/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/ConfigurationSpace/Basic.lean): 2 declarations (1 instance with no name), 1 with a docstring.

> Smooth manifolds without boundary.

## i. Overview

> The configuration space of a mechanical system is the manifold of its configurations.

## ii. Key results

> - `ConfigurationSpace` : a smooth manifold without boundary.

## iv. References

> * V. I. Arnold, Mathematical Methods of Classical Mechanics. [ref: arnold\_mechanics]

## A. Configuration spaces

**`ClassicalMechanics.ConfigurationSpace`**, a structure, [line 45](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/ConfigurationSpace/Basic.lean#L45).

> A smooth manifold without boundary.

```lean
structure ConfigurationSpace (I : ModelWithCorners ℝ E H) where
  /-- The configurations. -/
  carrier : Type*
  [topologicalSpace : TopologicalSpace carrier]
  [chartedSpace : ChartedSpace H carrier]
  [isManifold : IsManifold I ∞ carrier]
  [boundarylessManifold : BoundarylessManifold I carrier]
```

**An instance with no name**, [line 55](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/ConfigurationSpace/Basic.lean#L55).

```lean
instance : CoeSort (ConfigurationSpace I) (Type _)
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/ClassicalMechanics/ConfigurationSpace/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/ConfigurationSpace/Basic.lean)
