---
declaration: definition
origin: cited
lean: Cayley.Projective.score, Cayley.Projective.best
statement: formalized
---

# orbit_score

Put $B_0=I$, $B_1=\tau$. Let $x,y$ be as in Definition [tau](def-tau.md) and $A_0=(1,0,0,0)$, $A_1=(0,-y,x,0)$ be quaternions representing these rotations. The *orbit score* is

$$
F(X)=\max_{j=0,1}\|A_j\|^2(1+\operatorname{\mathrm{tr}}(B_j^T X)).
$$

## Depends on

- [tau](def-tau.md)

## Lean

Formalized as [`Cayley.Projective.score`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.score), [`Cayley.Projective.best`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.best).

## Sources

- [Noperthedron blueprint: chapters/reduction.tex, line 165](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/reduction.tex#L165)
