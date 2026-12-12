---
declaration: section
origin: cited
lean: AlgebraicGeometry.Space.IsGeometricallyIrreducible
statement: formalized
proof: formalized
---

# 72.13 Geometrically irreducible algebraic spaces

Section 72.13 of the Stacks Project, [Tag 0DMT](https://stacks.math.columbia.edu/tag/0DMT). 1 tag here is carried by 1 declaration of the repository (in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 0DMU, a definition

[Tag 0DMU](https://stacks.math.columbia.edu/tag/0DMU) in the Stacks Project.

**`AlgebraicGeometry.Space.IsGeometricallyIrreducible`**, a def in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Spaces/GeometricallyIntegral.lean, line 94](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/Spaces/GeometricallyIntegral.lean#L94).

> **Stacks 0DMU.** An algebraic space over a field `k` is *geometrically irreducible* when
> the space of points of its base change to every field extension of `k` is irreducible — in
> particular nonempty.

```lean
def IsGeometricallyIrreducible (X : (BigFppfOver B (Spec (.of k)) hk)ᵒᵖ ⥤ Type u) : Prop
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 72.13, Tag 0DMT](https://stacks.math.columbia.edu/tag/0DMT)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
