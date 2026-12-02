---
declaration: proposition
origin: cited
lean: CategoryTheory.Functor.essImage_mapGrp
statement: formalized
proof: formalized
---

# Essential image of a functor on monoid/group objects

If $F : C \to D$ is a fully faithful functor between cartesian-monoidal categories, then $\operatorname{Grp}(F) : \operatorname{Grp}(C) \hom \operatorname{Grp}(D)$ has the same essential image as $F$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [Equivalences lift to monoid/group object categories](0-grp-equiv.md)

## Proof

Transfer all diagrams.

## Lean

Formalized as [`CategoryTheory.Functor.essImage_mapGrp`](https://yaeldillies.github.io/toric/docs/find/#doc/CategoryTheory.Functor.essImage_mapGrp).

## Sources

- [Toric varieties blueprint: chapters/1-2-obj.tex, line 45](https://github.com/YaelDillies/toric/blob/328ab4965e0af3caebc2eac2f89ae81149b157a3/blueprint/src/chapters/1-2-obj.tex#L45)
