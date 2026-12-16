---
declaration: lemma
origin: cited
lean: Cayley.Checker.contact, Cayley.cayV_displacement, Cayley.dividedDisplacement_bound, Cayley.Projective.paired
statement: formalized
proof: formalized
---

# Paired contact

In a box meeting $\rho=0$, suppose $S$ is a vertex and $B_jS$ is its known paired outer vertex. The contact test implies $w\cdot QS\ge w\cdot B_j S$.

## Depends on

- [Tabulated scores](lem-scores.md)
- [tau_pair](../../the-reduction/step-b-the-relative-rotation/lem-tau-pair.md)
- [Rodrigues form](../../cayley-coordinates/lem-cayley-rodrigues.md)
- [faces](../../the-reduction/blowing-up-the-alignments/def-faces.md)
- [Copositivity certificate](../../quadratic-forms-on-a-box/thm-polar-bound.md)

## Proof

With $r=\rho c$ the exact displacement factors as

$$
D(r)(QS-B_jS)=2\rho B_j L(S),\qquad
L(S)=c\times S+\rho c\times(c\times S).
$$

The test gives

$$
D(r)w\cdot(Q\hat S-B_j\hat S)\ge 2\rho\cdot128E.
$$

For $\|c\|_\infty\le1$ and $0\le\rho\le2$, the coordinate error in $L$ is at most $10\varepsilon$. Applying $B_j$ gives at most $20\varepsilon$. The left side therefore changes by at most $2\rho\cdot20E$ when $\hat S$ is replaced by $S$. Since $D(r)>0$, the claimed comparison follows even at zero radius.

## Lean

Formalized as [`Cayley.Checker.contact`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.contact), [`Cayley.cayV_displacement`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.cayV_displacement), [`Cayley.dividedDisplacement_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.dividedDisplacement_bound), [`Cayley.Projective.paired`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.paired).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 142](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L142)
