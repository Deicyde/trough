---
declaration: proposition
origin: cited
lean: GroupLike.instGroup, GroupLike.instCommGroup
statement: formalized
proof: formalized
---

# Group-like elements form a group

Group-like elements $\operatorname{GrpLike} A$ of a bialgebra $A$ form a monoid.

Group-like elements $\operatorname{GrpLike} A$ of a Hopf algebra $A$ form a group.

## Depends on

- [Group-like elements](0-grp-like.md)

## Proof

Check that group-like elements are closed under unit, multiplication and inverses.

## Lean

Formalized as [`GroupLike.instGroup`](https://yaeldillies.github.io/toric/docs/find/#doc/GroupLike.instGroup), [`GroupLike.instCommGroup`](https://yaeldillies.github.io/toric/docs/find/#doc/GroupLike.instCommGroup).

## Sources

- [Toric varieties blueprint: chapters/2-3-hopf-algebras.tex, line 252](https://github.com/YaelDillies/toric/blob/51130c693ef6772a89e7c4311e2edaa40ef68699/blueprint/src/chapters/2-3-hopf-algebras.tex#L252)
