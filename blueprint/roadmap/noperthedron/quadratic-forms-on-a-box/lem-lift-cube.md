---
declaration: lemma
origin: cited
lean: Cayley.Polar.cube, Cayley.Polar.real_cube, Cayley.Polar.cube_nonneg
statement: formalized
proof: formalized
---

# Corner interpolation

Every lifted point in the box is a convex combination of the eight lifted corners $p_0,\ldots,p_7$.

## Depends on

- [Polarization of the gap](def-polar-gap.md)

## Proof

In normalized coordinates $t\in[-1,1]$ interpolate between endpoints with weights $(1-t)/2$ and $(1+t)/2$. Apply this to each of the three variables in succession. Every component of $r$ is a product of $\rho$ with an affine function of the face coordinates, so the interpolation recovers the exact lift.

## Lean

Formalized as [`Cayley.Polar.cube`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.cube), [`Cayley.Polar.real_cube`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.real_cube), [`Cayley.Polar.cube_nonneg`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.cube_nonneg).

## Sources

- [Noperthedron blueprint: chapters/polybounds.tex, line 39](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/polybounds.tex#L39)
