---
declaration: theorem
origin: cited
lean: Cayley.Projective.corners, Cayley.Projective.beats_box, Cayley.Projective.corner_beats, Cayley.Projective.domain_sound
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

The integer checker clears the positive denominators, checks the sign and squares the two sides to remove the norm. The same sign is used throughout the box. The left side is affine in each variable separately because the view and pose depend on disjoint sets of variables. The right side is convex in each variable by the triangle inequality. The strict inequality therefore persists between the endpoints of each interval. Interpolate one coordinate at a time to cover the entire box. By Lemma [group_approx](../../irrational-data/lem-group-approx.md) the corresponding exact score strictly beats the winner, contradicting Lemma [quat_score](../../the-reduction/two-alignment-charts/lem-quat-score.md).

## Lean

Formalized as [`Cayley.Projective.corners`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.corners), [`Cayley.Projective.beats_box`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.beats_box), [`Cayley.Projective.corner_beats`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.corner_beats), [`Cayley.Projective.domain_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.domain_sound).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 200](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L200)
