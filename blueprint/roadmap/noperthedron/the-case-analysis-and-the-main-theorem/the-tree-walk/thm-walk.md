---
declaration: theorem
origin: cited
lean: Cayley.Projective.tree_sound
statement: formalized
proof: formalized
---

# walk

If a tree is accepted on a box, then the box is covered.

## Depends on

- [split_cover](lem-split-cover.md)
- [gap_leaf_sound](../../boxes-and-leaf-certificates/witness-leaves/thm-gap-leaf-sound.md)
- [dom_leaf_sound](../../boxes-and-leaf-certificates/domain-leaves/thm-dom-leaf-sound.md)
- [bad](../../boxes-and-leaf-certificates/boxes/def-bad.md)

## Proof

Induction on the tree, using Lemma [split_cover](lem-split-cover.md) at the internal nodes and Theorems [gap_leaf_sound](../../boxes-and-leaf-certificates/witness-leaves/thm-gap-leaf-sound.md) and [dom_leaf_sound](../../boxes-and-leaf-certificates/domain-leaves/thm-dom-leaf-sound.md) at the leaves.

## Lean

Formalized as [`Cayley.Projective.tree_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.tree_sound).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 60](https://github.com/jcreedcmu/Noperthedron/blob/8de0a8066cfb07024a955184c1558d2c3eb0e1db/blueprint/src/chapters/main.tex#L60)
