---
declaration: definition
origin: cited
lean: Cayley.Checker.Normal, Cayley.Checker.gap, Cayley.Checker.checkNormal, Cayley.Checker.point, Cayley.Checker.blendS
statement: formalized
---

# gap_leaf

A witness leaf specifies two vertex indices $i,j$, an integer $0\le k\le8$, and two integer normals. The inner point is $S=((8-k)V_i+kV_j)/8$. In particular $k=0$ selects a vertex. Each normal names a maximizing outer vertex for the tabulated scores. The checker verifies the view signs and the support comparisons below.

## Depends on

- [box](../boxes/def-box.md)
- [blocked](../two-separating-normals/def-blocked.md)

## Lean

Formalized as [`Cayley.Checker.Normal`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.Normal), [`Cayley.Checker.gap`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.gap), [`Cayley.Checker.checkNormal`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.checkNormal), [`Cayley.Checker.point`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.point), [`Cayley.Checker.blendS`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.blendS).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 74](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L74)
