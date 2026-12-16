---
declaration: lemma
origin: cited
lean: Cayley.Projective.ordinary
statement: formalized
proof: formalized
---

# Support comparison

Away from the paired case the normal test implies $w\cdot QS\ge q+E$.

## Depends on

- [Tabulated scores](lem-scores.md)
- [Copositivity certificate](../../quadratic-forms-on-a-box/thm-polar-bound.md)
- [charts](../../the-reduction/two-alignment-charts/def-charts.md)

## Proof

The quadratic comparison, after removing positive integer scales, gives

$$
D(r)(w\cdot Q\hat S-q)\ge128E,\qquad D(r)=1+\|r\|^2.
$$

The denominator clears the Cayley rotation. Orthogonality bounds the error in each rotated coordinate by $2\varepsilon$, so the inner score changes by at most $2E$. Since $1\le D(r)\le13$, the margin covers this error and the outer error $E$.

## Lean

Formalized as [`Cayley.Projective.ordinary`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.ordinary).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 123](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L123)
