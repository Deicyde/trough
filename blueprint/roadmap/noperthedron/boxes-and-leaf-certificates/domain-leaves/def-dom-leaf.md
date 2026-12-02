---
declaration: definition
origin: cited
lean: Cayley.Checker.pDomOK
statement: formalized
---

# dom_leaf

A domain leaf names one condition of Definition [reduced](../../the-reduction/the-reduced-domain/def-reduced.md) that fails on the whole box:

1. (disk) $u^2 + v^2 > 1$, tested at the corner with the smallest $u$ and $v$, both of which must be nonnegative;
2. (wedge) $v > \frac{57}{128} u$, tested at the corner with the largest $u$ and the smallest $v$, where $u$ must be nonnegative;
3. (chart $k$) $\operatorname{\mathrm{tr}}(B_j^T Q_j(r)) < \operatorname{\mathrm{tr}}(B_k^T Q_j(r))$, a polynomial inequality after clearing $D_r$;
4. (orbit $e, g, a$) $F(Q_j(r)) < F(H^e Q_j(r) g_g)$, established through the term $\operatorname{\mathrm{tr}}(B_a^T H^e Q_j(r) g_g) - [a = 4]\,\frac18$ with $a \in \{0, 4\}$, again a polynomial inequality after clearing denominators, with the tabulated $\hat g_g$ in place of $g_g$ and an explicit error allowance.

## Depends on

- [reduced](../../the-reduction/the-reduced-domain/def-reduced.md)
- [box](../boxes/def-box.md)

## Lean

Formalized as [`Cayley.Checker.pDomOK`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.pDomOK).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 258](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/certificates.tex#L258)
