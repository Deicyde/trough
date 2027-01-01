---
declaration: theorem
origin: cited
lean: FlexibleDihedralAngles.thrm1_flexible_polyhedron_all_dihedrals_change, FlexibleDihedralAngles.probl1_affirmative, FlexibleDihedralAngles.thrm1_polyP, FlexibleDihedralAngles.isSpatialFlex_steffenFlex, FlexibleDihedralAngles.hasNoSelfIntersections_steffenFlex
statement: formalized
proof: formalized
---

# A flexible polyhedron without self-intersections, all of whose dihedral angles change

> A flexible polyhedron moves continuously while every face stays rigid. O. A. Zaslavsky constructed the 26-vertex, 72-edge, 48-triangle polyhedron in his 2019 graduate work, as credited by Alexandrov and Volokitin. Their proof answers Sabitov's question: the polyhedron is homeomorphic to the sphere and has a flex through embedded polyhedra along which all 72 dihedral angles vary. The project constructs it from copies of a modified Steffen polyhedron and separately verifies a local embedded flex of the original Steffen polyhedron.

*Quoted from the card [LeanPool/projects/flexible-dihedral-angles.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/flexible-dihedral-angles.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`FlexibleDihedralAngles.thrm1_flexible_polyhedron_all_dihedrals_change`](https://leanpool.github.io/lean-pool/LeanPool/FlexibleDihedralAngles/MainTheorem.html#FlexibleDihedralAngles.thrm1_flexible_polyhedron_all_dihedrals_change) (theorem; a main declaration), declared in [LeanPool/FlexibleDihedralAngles/MainTheorem.lean, line 116](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles/MainTheorem.lean#L116): “There is a triangulated sphere in three-space, embedded and homeomorphic to the round sphere, with a flex through embedded polyhedra along which no dihedral angle stays constant.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2406.14147, Theorem 1.”
- [`FlexibleDihedralAngles.probl1_affirmative`](https://leanpool.github.io/lean-pool/LeanPool/FlexibleDihedralAngles/MainTheorem.html#FlexibleDihedralAngles.probl1_affirmative) (theorem; a main declaration), declared in [LeanPool/FlexibleDihedralAngles/MainTheorem.lean, line 140](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles/MainTheorem.lean#L140): “Sabitov's question has a positive answer: a closed flexible polyhedron without self-intersections exists all of whose dihedral angles change during a flex.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2406.14147, Problem 1.”
- [`FlexibleDihedralAngles.thrm1_polyP`](https://leanpool.github.io/lean-pool/LeanPool/FlexibleDihedralAngles/MainTheorem.html#FlexibleDihedralAngles.thrm1_polyP) (theorem; a main declaration), declared in [LeanPool/FlexibleDihedralAngles/MainTheorem.lean, line 88](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles/MainTheorem.lean#L88): “The explicit polyhedron P has 26 vertices, 72 edges and 48 triangles, is embedded and homeomorphic to the sphere, and flexes as in Theorem 1.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2406.14147, Theorem 1 and its proof.”
- [`FlexibleDihedralAngles.isSpatialFlex_steffenFlex`](https://leanpool.github.io/lean-pool/LeanPool/FlexibleDihedralAngles/Steffen.html#FlexibleDihedralAngles.isSpatialFlex_steffenFlex) (theorem; a main declaration), declared in [LeanPool/FlexibleDihedralAngles/Steffen.lean, line 1271](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles/Steffen.lean#L1271): “The original Steffen polyhedron has a continuous flex that preserves every edge length.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2406.14147v2, Section 3.”
- [`FlexibleDihedralAngles.hasNoSelfIntersections_steffenFlex`](https://leanpool.github.io/lean-pool/LeanPool/FlexibleDihedralAngles/Steffen.html#FlexibleDihedralAngles.hasNoSelfIntersections_steffenFlex) (theorem; a main declaration), declared in [LeanPool/FlexibleDihedralAngles/Steffen.lean, line 1113](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles/Steffen.lean#L1113): “The original Steffen polyhedron stays free of self-intersections for small flex parameters.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2406.14147v2, Sections 3 and 5.”

## Project

- Authors: Google DeepMind.
- Source: *A flexible polyhedron without self-intersections in Euclidean 3-space, all of whose dihedral angles change during a flex (V. Alexandrov, E. Volokitin)*, [https://arxiv.org/abs/2406.14147](https://arxiv.org/abs/2406.14147).
- The card's note on its source: “The ten files of arxiv/2406.14147 are Google DeepMind's, copied with new module paths and the namespace FlexibleDihedralAngles. They use Mathlib and Tau Ceti only. The paper is CC BY 4.0, Sib. Math. J. 65 (2024). Its introduction cites Zaslavsky's 2019 work as reference [14].”
- Project repository: [google-deepmind/formal-papers-2024](https://github.com/google-deepmind/formal-papers-2024), at commit [386f845d](https://github.com/google-deepmind/formal-papers-2024/tree/386f845dce130a8604f86e8df99303918c544a9f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52B10, 52C25, 51M20.
- In Lean Pool: [LeanPool/FlexibleDihedralAngles](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles), from the card [LeanPool/projects/flexible-dihedral-angles.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/flexible-dihedral-angles.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/flexible-dihedral-angles.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/flexible-dihedral-angles.yaml)
- [Lean Pool at e17b2049: LeanPool/FlexibleDihedralAngles](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/FlexibleDihedralAngles)
