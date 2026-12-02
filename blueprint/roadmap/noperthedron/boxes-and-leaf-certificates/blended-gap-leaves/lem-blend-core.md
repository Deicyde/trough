---
declaration: lemma
origin: cited
lean: Cayley.gap_pt_sep, Cayley.gap_core_blend, Cayley.blendS_err
statement: formalized
proof: formalized
---

# blend_core

Let $p = (1 - \lambda) S_a + \lambda S_c$ with $0 \le \lambda \le 1$, and let $\hat S$ be within $\tfrac54 \cdot 2^{-60}$ of $p$ in every coordinate. If the per-vertex inequality of Theorem [Gap core](../the-blow-up/thm-gap-core.md) holds for $\hat S$ against every outer vertex, then $(s, s\,Q_j(r))$ is not a Rupert pair.

## Depends on

- [Gap core](../the-blow-up/thm-gap-core.md)
- [Separation criterion](../../rupert-pairs/shadows-and-the-separation-criterion/thm-separation.md)
- [vertex_approx](../../irrational-data/lem-vertex-approx.md)

## Proof

As in Theorem [Gap core](../the-blow-up/thm-gap-core.md), the inequality gives $\langle w, s T\rangle \le \langle w, s Q_j(r)\, p\rangle$ for every outer vertex $T$; the allowance $128$ leaves room for the larger error of $\hat S$. The right side is $(1 - \lambda) \langle w, s Q_j(r) S_a\rangle + \lambda \langle w, s Q_j(r) S_c\rangle$, so it is at most the larger of the two terms. Hence $S_a$ or $S_c$ lies beyond every outer vertex in the direction $w$, and Theorem [Separation criterion](../../rupert-pairs/shadows-and-the-separation-criterion/thm-separation.md) applies to it. The rounded blend of the tabulated vertices is within $2^{-60} + 2^{-160}$ of $p$.

## Lean

Formalized as [`Cayley.gap_pt_sep`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.gap_pt_sep), [`Cayley.gap_core_blend`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.gap_core_blend), [`Cayley.blendS_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.blendS_err).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 220](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/certificates.tex#L220)
