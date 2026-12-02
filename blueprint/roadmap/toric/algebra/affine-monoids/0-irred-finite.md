---
declaration: proposition
origin: cited
lean: finite_addIrreducible
statement: formalized
proof: formalized
---

# A salient finitely generated monoid has finitely many irreducible elements

If $M$ is a finitely generated monoid with a single unit, then only finitely many elements of $M$ are irreducible.

## Depends on

- [Irreducible element](0-irred.md)

## Proof depends on

- [Irreducible elements lie in all sets generating a salient monoid](0-irred-subset-gen.md)

## Proof

Let $S$ be a finite set generating $M$. Write $I$ the set of irreducible elements. By Proposition [Irreducible elements lie in all sets generating a salient monoid](0-irred-subset-gen.md), $I \subseteq S$. Hence $I$ is finite.

## Lean

Formalized as [`finite_addIrreducible`](https://yaeldillies.github.io/toric/docs/find/#doc/finite_addIrreducible).

## Sources

- [Toric varieties blueprint: chapters/2-2-affine-monoids.tex, line 99](https://github.com/YaelDillies/toric/blob/328ab4965e0af3caebc2eac2f89ae81149b157a3/blueprint/src/chapters/2-2-affine-monoids.tex#L99)
