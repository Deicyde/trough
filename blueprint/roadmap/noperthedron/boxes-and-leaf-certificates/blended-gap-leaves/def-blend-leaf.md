---
declaration: definition
origin: cited
lean: Cayley.Checker.pBlendOK, Cayley.Checker.blendS
statement: formalized
---

# blend_leaf

A blended gap leaf names two inner vertices $S_a$, $S_c$, an integer $0 \le k \le 8$ and a direction $(w_0, w_1) \ne 0$. Its inner point is $\hat S = \lfloor ((8 - k) \hat S_a + k \hat S_c) / 8 \rfloor$, the tabulated point on the segment from $S_a$ to $S_c$, rounded down. The leaf passes if the test of Definition [gap_leaf](../gap-leaves/def-gap-leaf.md) passes with $\hat S$ in place of the tabulated inner vertex and with no paired vertex: every outer vertex must pass the quick test or the full test.

## Depends on

- [gap_leaf](../gap-leaves/def-gap-leaf.md)

## Lean

Formalized as [`Cayley.Checker.pBlendOK`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.pBlendOK), [`Cayley.Checker.blendS`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.blendS).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 207](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/certificates.tex#L207)
