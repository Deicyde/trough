---
declaration: theorem
origin: cited
lean: Cayley.Projective.not_rupert_of_cover
statement: formalized
proof: formalized
---

# Reduction

If $\operatorname{\mathbf{P}}$ is Rupert, then there is a reduced $(u, v, j, r)$ such that $(s,s\,Q_j(r))$ is a Rupert pair for some $s\in SO(3)$ with $s^T e_z$ a positive multiple of $n(u,v)$.

## Depends on

- [exists_rup_pair](../../rupert-pairs/shadows-and-the-separation-criterion/lem-exists-rup-pair.md)
- [step_outer](../step-a-the-outer-view/lem-step-outer.md)
- [step_orbit](../step-b-the-relative-rotation/lem-step-orbit.md)
- [step_chart](../two-alignment-charts/lem-step-chart.md)
- [reduced](def-reduced.md)

## Proof

Lemma [exists_rup_pair](../../rupert-pairs/shadows-and-the-separation-criterion/lem-exists-rup-pair.md) gives a Rupert pair in $SO(3)$. Apply Step A (Lemma [step_outer](../step-a-the-outer-view/lem-step-outer.md)), then Step B (Lemma [step_orbit](../step-b-the-relative-rotation/lem-step-orbit.md)) to the relative rotation. Lemmas [quat_score](../two-alignment-charts/lem-quat-score.md) and [step_chart](../two-alignment-charts/lem-step-chart.md) place the maximizer in one of the two bounded charts.

## Lean

Formalized as [`Cayley.Projective.not_rupert_of_cover`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.not_rupert_of_cover).

## Sources

- [Noperthedron blueprint: chapters/reduction.tex, line 273](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/reduction.tex#L273)
