---
declaration: lemma
origin: cited
lean: Cayley.Projective.turn, Cayley.Projective.turn_eq
statement: formalized
proof: formalized
---

# turn

For $s\in SO(3)$ with $s^T e_z=d\,n$, where $n=n(u,v)$, the half-turn about the viewing ray is

$$
H(n)=s^T R_z(\pi)s=\frac{2nn^T-(n\cdot n)I}{n\cdot n}.
$$

## Depends on

- [view](../../cayley-coordinates/projective-views/def-view.md)

## Proof

Conjugate $R_z(\pi)=2e_z e_z^T-I$ by $s$ and use $d^2(n\cdot n)=1$.

## Lean

Formalized as [`Cayley.Projective.turn`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.turn), [`Cayley.Projective.turn_eq`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.turn_eq).

## Sources

- [Noperthedron blueprint: chapters/reduction.tex, line 101](https://github.com/jcreedcmu/Noperthedron/blob/8de0a8066cfb07024a955184c1558d2c3eb0e1db/blueprint/src/chapters/reduction.tex#L101)
