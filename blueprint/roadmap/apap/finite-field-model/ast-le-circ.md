---
declaration: lemma
origin: cited
lean: cLpNorm_conv_le_cLpNorm_dconv
statement: formalized
proof: formalized
---

# ast_le_circ

For any function $f:G\to \mathbb{C}$ and integer $k\geq 1$

$$
\| f\ast f\|_{2k}\leq \| f\circ f\|_{2k}.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Proof

To finish, similar trick to unbalancing.

## Lean

Formalized as [`cLpNorm_conv_le_cLpNorm_dconv`](https://yaeldillies.github.io/apap/docs/find/#doc/cLpNorm_conv_le_cLpNorm_dconv).

## Sources

- [Kelley-Meka bound blueprint: chapter/ff.tex, line 63](https://github.com/YaelDillies/apap/blob/04de0e7386c0cab0403ae00a1253f78f53b3d0e8/blueprint/src/chapter/ff.tex#L63)
