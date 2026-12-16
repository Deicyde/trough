---
declaration: lemma
origin: cited
lean: Cayley.Projective.mem_root, Cayley.Projective.root_inv, Cayley.Projective.sufficient
statement: formalized
proof: formalized
---

# Coverage

Every reduced $(u, v, j, r)$ is an admissible point of one of the root boxes of chart $j$.

## Depends on

- [root_boxes](def-root-boxes.md)
- [reduced](../../the-reduction/the-reduced-domain/def-reduced.md)
- [bad](../../boxes-and-leaf-certificates/boxes/def-bad.md)
- [exists_face](../../the-reduction/blowing-up-the-alignments/lem-exists-face.md)

## Proof

The view already lies in the unit square. Apply Lemma [exists_face](../../the-reduction/blowing-up-the-alignments/lem-exists-face.md) to $(r_0,r_1,2r_2)$ with the bound $R_j$ of Lemma [step_chart](../../the-reduction/two-alignment-charts/lem-step-chart.md). Scaling the last component back by one half gives the required coordinates.

## Lean

Formalized as [`Cayley.Projective.mem_root`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.mem_root), [`Cayley.Projective.root_inv`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.root_inv), [`Cayley.Projective.sufficient`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.sufficient).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 16](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/main.tex#L16)
