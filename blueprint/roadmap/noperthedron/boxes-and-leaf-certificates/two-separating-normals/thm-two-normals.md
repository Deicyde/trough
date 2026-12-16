---
declaration: theorem
origin: cited
lean: Cayley.Projective.screen_score, Cayley.Projective.two_normals
statement: formalized
proof: formalized
---

# two_normals

If a witness exists and $R^T e_z$ is a positive multiple of $n$, then $(R,RQ)$ is not a Rupert pair.

## Depends on

- [blocked](def-blocked.md)
- [Separation criterion](../../rupert-pairs/shadows-and-the-separation-criterion/thm-separation.md)

## Proof

Form the vector

$$
w_* = -(n\cdot b)a+(n\cdot a)b.
$$

Both coefficients are positive, so $w_*$ inherits the two support inequalities. In particular $w_*\cdot QS>0$, hence $w_*\ne0$. The two terms cancel in $n\cdot w_*$. Thus $Rw_*$ has last coordinate zero. Its first two coordinates give a nonzero screen direction whose score on $Rx$ is $w_*\cdot x$ by orthogonality. Apply Theorem [Separation criterion](../../rupert-pairs/shadows-and-the-separation-criterion/thm-separation.md).

## Lean

Formalized as [`Cayley.Projective.screen_score`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.screen_score), [`Cayley.Projective.two_normals`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.two_normals).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 47](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L47)
