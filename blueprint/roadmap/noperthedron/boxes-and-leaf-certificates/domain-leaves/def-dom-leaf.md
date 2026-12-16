---
declaration: definition
origin: cited
lean: Cayley.Checker.domain, Cayley.Checker.frame, Cayley.Checker.corner, Cayley.Projective.Beats
statement: formalized
---

# dom_leaf

A domain leaf fixes a competing base $a$, a phase index $k$, a half-turn bit $e$ and a sign $\sigma\in\{-1,1\}$. At all 32 corners it tests

$$
\sigma\langle N_e q_j(r)\widehat G_k,A_a\rangle
> \|N_e\|\,(\|A_j\|^2+2^{-60})
$$

in the unscaled units of Definition [orbit_score](../../the-reduction/step-b-the-relative-rotation/def-orbit-score.md).

## Depends on

- [reduced](../../the-reduction/the-reduced-domain/def-reduced.md)
- [box](../boxes/def-box.md)
- [charts](../../the-reduction/two-alignment-charts/def-charts.md)

## Lean

Formalized as [`Cayley.Checker.domain`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.domain), [`Cayley.Checker.frame`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.frame), [`Cayley.Checker.corner`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.corner), [`Cayley.Projective.Beats`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.Beats).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 186](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L186)
