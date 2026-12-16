---
declaration: definition
origin: cited
lean: Cayley.Checker.Lift, Cayley.Checker.polarImage, Cayley.Checker.gapScore, Cayley.Polar.Form.eval, Cayley.Projective.form_real
statement: formalized
---

# Polarization of the gap

Let $Q=B_j\mathrm{Cay}(r)$ and $D=1+\|r\|^2$. For a tabulated point $\hat S$, normal $w$, outer score $q$ and error allowance $E$, put

$$
g(p)=D(w\cdot Q\hat S-q)-128E.
$$

At contact replace $q$ by $w\cdot B_j\hat S$ and multiply the margin $128E$ by $2\rho$. Since $D Q$ is quadratic in $r$, homogenizing with the first coordinate gives $g(p)=p^T M p$ for a symmetric matrix $M$. The associated bilinear form is $A(p,p')=p^T M p'$. The checker clears positive denominators to use integer coefficients.

## Depends on

- [charts](../the-reduction/two-alignment-charts/def-charts.md)
- [faces](../the-reduction/blowing-up-the-alignments/def-faces.md)
- [Rodrigues form](../cayley-coordinates/lem-cayley-rodrigues.md)

## Lean

Formalized as [`Cayley.Checker.Lift`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.Lift), [`Cayley.Checker.polarImage`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.polarImage), [`Cayley.Checker.gapScore`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.gapScore), [`Cayley.Polar.Form.eval`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.Form.eval), [`Cayley.Projective.form_real`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.form_real).

## Sources

- [Noperthedron blueprint: chapters/polybounds.tex, line 9](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/polybounds.tex#L9)
