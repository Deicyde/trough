---
declaration: lemma
origin: cited
lean: Cayley.Projective.Represents.prod, Cayley.Projective.Represents.score, Cayley.Projective.positive_score, Cayley.Projective.choose
statement: formalized
proof: formalized
---

# quat_score

An orbit maximum can be written $Q=Q_j(r)$ with

$$
|\langle N_e q_j(r)G_k,A_a\rangle|\le\|N_e\|\,\|A_j\|^2
\quad\text{for every }e,k,a.
$$

## Depends on

- [charts](def-charts.md)
- [step_orbit](../step-b-the-relative-rotation/lem-step-orbit.md)
- [cayley_surj](../../cayley-coordinates/thm-cayley-surj.md)

## Proof

For either base and any quaternion $q$ representing $X$, expanding the rotation matrices gives $\|q\|^2\|A_j\|^2(1+\operatorname{\mathrm{tr}}(B_j^T X))=4\langle q,A_j\rangle^2$. The maximum is positive. Choose a base making the last diagonal entry of $B_j^T Q$ nonnegative, then an axial symmetry making the sum of the first two nonnegative. For the maximizing base, Theorem [cayley_surj](../../cayley-coordinates/thm-cayley-surj.md) therefore gives the desired Cayley vector. Now $\langle q_j(r),A_j\rangle=\|A_j\|^2$. Comparing with the competitor and using multiplicativity of the quaternion norm gives the inequality.

## Lean

Formalized as [`Cayley.Projective.Represents.prod`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.Represents.prod), [`Cayley.Projective.Represents.score`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.Represents.score), [`Cayley.Projective.positive_score`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.positive_score), [`Cayley.Projective.choose`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.choose).

## Sources

- [Noperthedron blueprint: chapters/reduction.tex, line 210](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/reduction.tex#L210)
