---
declaration: lemma
origin: cited
lean: Cayley.Checker.viewOK, Cayley.Projective.viewOK_sound
statement: formalized
proof: formalized
---

# View signs

The view test for $w=a$ or $w=-b$ implies $n(u,v)\cdot w>0$ throughout the admissible part of the box.

## Depends on

- [gap_leaf](def-gap-leaf.md)

## Proof

The score is $w_z+u(w_x-w_z+57v w_y/128)$. Since $u\ge0$, choose the lower endpoint of $v$ if $w_y\ge0$, and the upper endpoint otherwise. The remaining expression is affine in $u$. Its minimum is the value at the centre minus the absolute slope times the radius.

## Lean

Formalized as [`Cayley.Checker.viewOK`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.viewOK), [`Cayley.Projective.viewOK_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.viewOK_sound).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 86](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L86)
