---
declaration: definition
origin: cited
lean: Cayley.Projective.Blocked
statement: formalized
---

# blocked

For a viewing ray $n=n(u,v)$ and relative rotation $Q$, a witness consists of a single point $S\in\operatorname{\mathbf{P}}$ and two vectors $a,b\in\operatorname{\mathbb{R}}^3$ such that

$$
n\cdot a>0>n\cdot b,\qquad
w\cdot QS>0,\qquad w\cdot QS\ge w\cdot T
$$

for both $w\in\{a,b\}$ and every vertex $T$ of $\operatorname{\mathbf{P}}$.

## Depends on

- [view](../../cayley-coordinates/projective-views/def-view.md)
- [noperthedron](../../the-noperthedron/definition-of-the-noperthedron/def-noperthedron.md)

## Lean

Formalized as [`Cayley.Projective.Blocked`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.Blocked).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 33](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L33)
