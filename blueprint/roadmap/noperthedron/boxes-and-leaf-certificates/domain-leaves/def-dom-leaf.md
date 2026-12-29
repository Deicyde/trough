---
declaration: definition
origin: cited
lean: Cayley.Checker.domain, Cayley.Checker.frame, Cayley.Checker.poseMin, Cayley.Projective.Beats
statement: formalized
---

# dom_leaf

A domain leaf fixes a competing base $a$, a phase index $k$, a half-turn bit $e$ and a sign $\sigma\in\{-1,1\}$. At each of the four corners of the viewing rectangle it tests whether every rotation in the box satisfies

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

Formalized as [`Cayley.Checker.domain`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.domain), [`Cayley.Checker.frame`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.frame), [`Cayley.Checker.poseMin`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.poseMin), [`Cayley.Projective.Beats`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.Beats).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 190](https://github.com/jcreedcmu/Noperthedron/blob/5ed2491642ba6eb31050116ce291229b2af6e2fb/blueprint/src/chapters/certificates.tex#L190)
