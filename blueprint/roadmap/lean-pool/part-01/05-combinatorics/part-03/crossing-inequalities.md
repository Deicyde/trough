---
declaration: theorem
origin: cited
lean: PaperLib.SimpleGraph.IsKPlanar.ackerman_fourPlanar_ncard_edgeSet_le, PaperLib.SimpleGraph.pach_radoicic_tardos_toth_linear_crossing_le, PaperLib.SimpleGraph.ackerman_linear_topologicalCrossingNumber_le_of_four_le, PaperLib.SimpleGraph.ackerman_linear_topologicalCrossingNumber_ge, PaperLib.SimpleGraph.ackerman_sharp_div_le_topologicalCrossingNumber, PaperLib.SimpleGraph.ackerman_div_le_topologicalCrossingNumber
statement: formalized
proof: formalized
---

# Four-planar graphs and the crossing lemma

> Planarization by finite permutations proves the four-planar edge bound and the linear crossing inequality of Pach, Radoičić, Tardos and Tóth. Greedy deletion and vertex sampling give four further inequalities, including Ackerman's dense crossing lemma. The drawing model places vertices at distinct points of the plane and represents each edge by an injective continuous arc whose reverse has the same image. Arc interiors avoid vertices. Incident edges have disjoint interiors. Pairs of distinct edges have finitely many interior meetings, and no point belongs to three edge interiors. The crossing number is the minimum, over all such drawings, of the total count of unordered pairs of distinct edges together with a point common to their interiors. Tangencies and repeated meetings of a pair at different points count.

*Quoted from the card [LeanPool/projects/crossing-inequalities.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/crossing-inequalities.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PaperLib.SimpleGraph.IsKPlanar.ackerman_fourPlanar_ncard_edgeSet_le`](https://leanpool.github.io/lean-pool/LeanPool/CrossingInequalities/Bounds.html#PaperLib.SimpleGraph.IsKPlanar.ackerman_fourPlanar_ncard_edgeSet_le) (theorem; a main declaration), declared in [LeanPool/CrossingInequalities/Bounds.lean, line 148](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities/Bounds.lean#L148): “If a finite simple graph on at least four vertices has a drawing satisfying all the conditions above with at most four pairwise interior meetings along each edge, its edge count is at most six times the vertex count minus twelve. This variant allows balanced lenses between independent edges and counts tangential meetings.” Its source, as the card gives it: “Variant of Ackerman, arXiv:1509.01932v2, Theorem 4 and the remark at the end of Section 2 (p. 38). The extension described in that remark excludes balanced lenses.”
- [`PaperLib.SimpleGraph.pach_radoicic_tardos_toth_linear_crossing_le`](https://leanpool.github.io/lean-pool/LeanPool/CrossingInequalities/Bounds.html#PaperLib.SimpleGraph.pach_radoicic_tardos_toth_linear_crossing_le) (theorem; a main declaration), declared in [LeanPool/CrossingInequalities/Bounds.lean, line 95](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities/Bounds.lean#L95): “For at least three vertices, the crossing number is at least four times the edge count minus 103/6 times the vertex count less two.” Its source, as the card gives it: “Pach, Radoičić, Tardos and Tóth, Corollary 4.1, p. 543, DOI 10.1007/s00454-006-1264-9.”
- [`PaperLib.SimpleGraph.ackerman_linear_topologicalCrossingNumber_le_of_four_le`](https://leanpool.github.io/lean-pool/LeanPool/CrossingInequalities/Bounds.html#PaperLib.SimpleGraph.ackerman_linear_topologicalCrossingNumber_le_of_four_le) (theorem; a main declaration), declared in [LeanPool/CrossingInequalities/Bounds.lean, line 166](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities/Bounds.lean#L166): “For at least four vertices, the crossing number is at least five times the edge count minus 139/6 times the vertex count less two.” Its source, as the card gives it: “Ackerman, arXiv:1509.01932v2, Theorem 5.”
- [`PaperLib.SimpleGraph.ackerman_linear_topologicalCrossingNumber_ge`](https://leanpool.github.io/lean-pool/LeanPool/CrossingInequalities/Bounds.html#PaperLib.SimpleGraph.ackerman_linear_topologicalCrossingNumber_ge) (theorem; a main declaration), declared in [LeanPool/CrossingInequalities/Bounds.lean, line 177](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities/Bounds.lean#L177): “For every finite simple graph, the crossing number is at least five times the edge count minus 139/6 times the vertex count.” Its source, as the card gives it: “Ackerman, arXiv:1509.01932v2, Section 3, linear estimate used for sampling.”
- [`PaperLib.SimpleGraph.ackerman_sharp_div_le_topologicalCrossingNumber`](https://leanpool.github.io/lean-pool/LeanPool/CrossingInequalities/Bounds.html#PaperLib.SimpleGraph.ackerman_sharp_div_le_topologicalCrossingNumber) (theorem; a main declaration), declared in [LeanPool/CrossingInequalities/Bounds.lean, line 199](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities/Bounds.lean#L199): “For a positive vertex count and edge count at least 6.95 times the vertex count, the crossing number is at least 2000/57963 times the cube of the edge count divided by the square of the vertex count.” Its source, as the card gives it: “Ackerman, arXiv:1509.01932v2, proof of Theorem 6, p. 39.”
- [`PaperLib.SimpleGraph.ackerman_div_le_topologicalCrossingNumber`](https://leanpool.github.io/lean-pool/LeanPool/CrossingInequalities/Bounds.html#PaperLib.SimpleGraph.ackerman_div_le_topologicalCrossingNumber) (theorem; a main declaration), declared in [LeanPool/CrossingInequalities/Bounds.lean, line 214](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities/Bounds.lean#L214): “Under the same density and positivity hypotheses, the crossing number is at least the cube of the edge count divided by 29 times the square of the vertex count.” Its source, as the card gives it: “Ackerman, arXiv:1509.01932v2, Theorem 6, dense case.”

## Project

- Authors: Caius Folkerts, The Formal Papers Authors.
- Source: *Four-planar graphs and the crossing lemma*.
- Project repository: [caiusdfolkerts/crossing-inequalities](https://github.com/caiusdfolkerts/crossing-inequalities), at commit [d3d8f366](https://github.com/caiusdfolkerts/crossing-inequalities/tree/d3d8f366d307f2d8d4752aac8058448d5d7fae1c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C10, 05C35.
- In Lean Pool: [LeanPool/CrossingInequalities](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities), from the card [LeanPool/projects/crossing-inequalities.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/crossing-inequalities.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/crossing-inequalities.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/crossing-inequalities.yaml)
- [Lean Pool at e17b2049: LeanPool/CrossingInequalities](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CrossingInequalities)
