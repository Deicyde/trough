---
declaration: section
origin: cited
lean: Stacks.Descent.isImmersion_isLocalAtTarget_fppf, AlgebraicGeometry.isDominant_isLocalAtTarget_fppf
statement: formalized
proof: formalized
---

# 35.24 Properties of morphisms local in the fppf topology on the target

Section 35.24 of the Stacks Project, [Tag 02YL](https://stacks.math.columbia.edu/tag/02YL). 2 tags here are carried by 1 declaration of the repository (in StacksFrontier) and 1 registered declaration, quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e).

## Tag 02YM, a lemma

[Tag 02YM](https://stacks.math.columbia.edu/tag/02YM) in the Stacks Project.

Declarations registered for the tag:

- [`Stacks.Descent.isImmersion_isLocalAtTarget_fppf`](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Descent/MorphismPropertyTopology/FppfLocalAtTarget.lean#L332), declared in the repository, registered with `add_to_stacks` in [StacksFrontier/AlgebraicGeometry/Descent/MorphismPropertyTopology/FppfLocalAtTarget.lean, line 338](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Descent/MorphismPropertyTopology/FppfLocalAtTarget.lean#L338) (StacksFrontier).

## Tag 0H8J, a lemma

[Tag 0H8J](https://stacks.math.columbia.edu/tag/0H8J) in the Stacks Project.

**`AlgebraicGeometry.isDominant_isLocalAtTarget_fppf`**, an instance in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/Descent/LocalOnTarget/Dominant.lean, line 112](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/AlgebraicGeometry/Descent/LocalOnTarget/Dominant.lean#L112). References: EGA I (2.2.8), “more general”.

> **Stacks Project, Tag 0H8J.** Being dominant is fppf local on the base.

```lean
instance isDominant_isLocalAtTarget_fppf :
    MorphismProperty.IsLocalAtTarget (@IsDominant : MorphismProperty Scheme.{u})
      Scheme.fppfPrecoverage
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 35.24, Tag 02YL](https://stacks.math.columbia.edu/tag/02YL)
- [AxiomMath/Stacks at d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e)
