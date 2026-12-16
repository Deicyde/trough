---
declaration: lemma
origin: cited
lean: Cayley.Projective.norm_delta, Cayley.Projective.norm_rot, Cayley.Projective.no_winner
statement: formalized
proof: formalized
---

# group_approx

Write $\widehat G_k$ for the quaternion obtained by using the two table entries in $G_k$. With the unscaled bases of Definition [orbit_score](../the-reduction/step-b-the-relative-rotation/def-orbit-score.md), the change in $\langle N_e q_j(r)G_k,A_a\rangle$ is at most $2^{-60}\|N_e\|$ on the reduced domain.

## Depends on

- [trig_table](lem-trig-table.md)
- [charts](../the-reduction/two-alignment-charts/def-charts.md)

## Proof

Lemma [trig_table](lem-trig-table.md) gives $\|\widehat G_k-G_k\|\le 2^{-70}$. The bases have norm at most one, and $\|(1,r)\|\le 4$. Multiplicativity of the quaternion norm and the Cauchy–Schwarz inequality bound the error by $4\cdot2^{-70}\|N_e\|$.

## Lean

Formalized as [`Cayley.Projective.norm_delta`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.norm_delta), [`Cayley.Projective.norm_rot`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.norm_rot), [`Cayley.Projective.no_winner`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.no_winner).

## Sources

- [Noperthedron blueprint: chapters/data.tex, line 74](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/data.tex#L74)
