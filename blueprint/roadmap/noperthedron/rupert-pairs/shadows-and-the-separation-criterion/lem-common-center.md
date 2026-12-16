---
declaration: lemma
origin: cited
lean: common_center
statement: formalized
proof: formalized
---

# Common centre

Let $K, L \subseteq \operatorname{\mathbb{R}}^2$ be point-symmetric and let $L$ be convex. If $o + K \subseteq L$ for some $o \in \operatorname{\mathbb{R}}^2$, then $K \subseteq L$.

## Depends on

- [pointsymmetric](../../the-noperthedron/definition-of-the-noperthedron/def-pointsymmetric.md)

## Proof

By symmetry, $-o + K = -(o + K) \subseteq L$. Every $k \in K$ is the midpoint of $o + k \in L$ and $-o + k \in L$, so $k \in L$ by convexity.

## Lean

Formalized as [`common_center`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/common_center).

## Sources

- [Noperthedron blueprint: chapters/prelims.tex, line 41](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/prelims.tex#L41)
