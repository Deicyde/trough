---
declaration: theorem
origin: cited
lean: Cayley.Projective.poseMin_le, Cayley.Projective.beats_mix, Cayley.Projective.beats_box, Cayley.Projective.corner_beats, Cayley.Projective.domain_sound
statement: formalized
proof: formalized
---

# dom_leaf_sound

A passing domain leaf contains no admissible point.

## Depends on

- [dom_leaf](def-dom-leaf.md)
- [quat_score](../../the-reduction/two-alignment-charts/lem-quat-score.md)
- [group_approx](../../irrational-data/lem-group-approx.md)

## Proof

Fix a viewing corner. The left side has the form $C+\rho(\alpha+\beta s_0+\gamma s_1)$, while the right side is constant. On a coordinate interval with centre $l$ and radius $h$, the minimum of $mx$ is $ml-|m|h$. Since $\rho\ge0$, we may first minimize the two direction terms independently and then minimize the resulting linear term in $\rho$. The integer checker clears positive denominators, checks positivity of this minimum and squares both sides to remove the norm.

Now fix any rotation in the box. With the same sign at all four viewing corners, the left side is affine in each viewing coordinate. The right side is convex in each by the triangle inequality. The strict inequality persists as we interpolate along each axis. By Lemma [group_approx](../../irrational-data/lem-group-approx.md) the corresponding exact score strictly beats the winner, contradicting Lemma [quat_score](../../the-reduction/two-alignment-charts/lem-quat-score.md).

## Lean

Formalized as [`Cayley.Projective.poseMin_le`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.poseMin_le), [`Cayley.Projective.beats_mix`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.beats_mix), [`Cayley.Projective.beats_box`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.beats_box), [`Cayley.Projective.corner_beats`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.corner_beats), [`Cayley.Projective.domain_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.domain_sound).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 205](https://github.com/jcreedcmu/Noperthedron/blob/5ed2491642ba6eb31050116ce291229b2af6e2fb/blueprint/src/chapters/certificates.tex#L205)
