---
declaration: theorem
origin: cited
lean: SteffenPolyhedron.steffenPolyhedron_isEmbedded, SteffenPolyhedron.steffenFlex_isFlexOf, SteffenPolyhedron.exists_pos_forall_isEmbeddedPolyhedron_steffenFlex, SteffenPolyhedron.steffenFlex_isEmbedded_at_arcsin_9_40, SteffenPolyhedron.steffenFlex_not_isEmbedded_at_arcsin_19_80
statement: formalized
proof: formalized
---

# Steffen's flexible polyhedron is embedded

> Steffen's polyhedron is a triangulated sphere in three-space, with nine vertices and fourteen triangles, that flexes: it moves continuously while every face stays rigid. The project proves, after Alexandrov and Volokitin, that it is embedded, that it carries a continuous nontrivial flex, and that the flexed polyhedron stays embedded for small parameters. At t = arcsin(9/40), about 13.0 degrees, it is still embedded; at t = arcsin(19/80), about 13.7 degrees, two faces meet. Determinant signs bounded by interval arithmetic certify these configurations, which the paper tests numerically. The Lean development also gives exact formulas for the displacement of the moving vertex at the smaller sample angle.

*Quoted from the card [LeanPool/projects/steffen-polyhedron.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/steffen-polyhedron.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SteffenPolyhedron.steffenPolyhedron_isEmbedded`](https://leanpool.github.io/lean-pool/LeanPool/SteffenPolyhedron/AlgorithmAndMain.html#SteffenPolyhedron.steffenPolyhedron_isEmbedded) (theorem; a main declaration), declared in [LeanPool/SteffenPolyhedron/AlgorithmAndMain.lean, line 768](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron/AlgorithmAndMain.lean#L768): “Steffen's flexible polyhedron, with nine vertices and fourteen triangles, is embedded.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2508.02392, Section 4, Main Theorem.”
- [`SteffenPolyhedron.steffenFlex_isFlexOf`](https://leanpool.github.io/lean-pool/LeanPool/SteffenPolyhedron/Flex.html#SteffenPolyhedron.steffenFlex_isFlexOf) (theorem; a main declaration), declared in [LeanPool/SteffenPolyhedron/Flex.lean, line 1186](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron/Flex.lean#L1186): “Steffen's polyhedron has a continuous nontrivial flex on (-1/2, 1/2) that keeps every edge length.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2508.02392, Section 2 (the flex); the interval (-1/2, 1/2) is chosen in the Lean development.”
- [`SteffenPolyhedron.exists_pos_forall_isEmbeddedPolyhedron_steffenFlex`](https://leanpool.github.io/lean-pool/LeanPool/SteffenPolyhedron/FlexEmbeddedness.html#SteffenPolyhedron.exists_pos_forall_isEmbeddedPolyhedron_steffenFlex) (theorem; a main declaration), declared in [LeanPool/SteffenPolyhedron/FlexEmbeddedness.lean, line 110](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron/FlexEmbeddedness.lean#L110): “For every parameter small enough, the flexed polyhedron is embedded.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2508.02392, Section 5.”
- [`SteffenPolyhedron.steffenFlex_isEmbedded_at_arcsin_9_40`](https://leanpool.github.io/lean-pool/LeanPool/SteffenPolyhedron/FlexEmbeddedness.html#SteffenPolyhedron.steffenFlex_isEmbedded_at_arcsin_9_40) (theorem; a main declaration), declared in [LeanPool/SteffenPolyhedron/FlexEmbeddedness.lean, line 1037](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron/FlexEmbeddedness.lean#L1037): “At the parameter arcsin(9/40) the flexed polyhedron is embedded.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2508.02392, Section 5.”
- [`SteffenPolyhedron.steffenFlex_not_isEmbedded_at_arcsin_19_80`](https://leanpool.github.io/lean-pool/LeanPool/SteffenPolyhedron/FlexEmbeddedness.html#SteffenPolyhedron.steffenFlex_not_isEmbedded_at_arcsin_19_80) (theorem; a main declaration), declared in [LeanPool/SteffenPolyhedron/FlexEmbeddedness.lean, line 1230](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron/FlexEmbeddedness.lean#L1230): “At the parameter arcsin(19/80) the flexed polyhedron intersects itself.” Its source, as the card gives it: “Alexandrov and Volokitin, arXiv:2508.02392, Section 5.”

## Project

- Authors: Google DeepMind.
- Source: *Steffen's flexible polyhedron is embedded. A proof via symbolic computations (V. Alexandrov, E. Volokitin)*, [https://arxiv.org/abs/2508.02392](https://arxiv.org/abs/2508.02392).
- The card's note on its source: “The seven files of arxiv/2508.02392 are Google DeepMind's, copied with new module paths and the namespace SteffenPolyhedron. The files in PaperLib/ come from PaperLib, google-deepmind/ formal-papers, release v4.36.0, commit 73c76b4ba5589d4214cc55baeacc7d3984d29c86 (Apache-2.0), trimmed to the declarations this project uses. The paper is CC BY 4.0, J. Geom. Graph. 29 (2025), 79-88. The flex construction is the paper's. The Lean development adds the explicit parameter interval (-1/2, 1/2), versions of Lemma 1 for possibly disconnected complexes of dimension at most two, and the exact volume along this flex.”
- Project repository: [google-deepmind/formal-papers-2025](https://github.com/google-deepmind/formal-papers-2025), at commit [2b76adaa](https://github.com/google-deepmind/formal-papers-2025/tree/2b76adaaed316373e74e4d8467083fc1f8d8b6c7).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52B10, 52C25, 57Q15.
- In Lean Pool: [LeanPool/SteffenPolyhedron](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron), from the card [LeanPool/projects/steffen-polyhedron.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/steffen-polyhedron.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/steffen-polyhedron.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/steffen-polyhedron.yaml)
- [Lean Pool at e17b2049: LeanPool/SteffenPolyhedron](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SteffenPolyhedron)
