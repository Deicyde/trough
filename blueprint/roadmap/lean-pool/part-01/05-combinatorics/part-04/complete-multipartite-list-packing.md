---
declaration: theorem
origin: cited
lean: CambieBatenburgDaviesKang230301246.existsListPackingGapTwo_true, CambieBatenburgDaviesKang230301246.gmdFinGraph_gap_ge_two, CambieBatenburgDaviesKang230301246.gmdFinGraph_isChoosable, CambieBatenburgDaviesKang230301246.gmdFinGraph_not_isListPackable
statement: formalized
proof: formalized
---

# List packing gaps in complete multipartite graphs

> Formalizes an affirmative answer to Problem 24 of Cambie, Cames van Batenburg, Davies, and Kang. Complete multipartite graphs with m two-vertex parts and d three-vertex parts are (m+d)-choosable when m ≥ 1 and 10d ≤ m+16. For positive m and d they are not (m+⌈4d/3⌉−1)-list-packable. In particular the 62-vertex example with m=25 and d=4 has list packing number at least two above its list chromatic number. The implementation develops list-packing transport and Hall-based coloring constructions.

*Quoted from the card [LeanPool/projects/complete-multipartite-list-packing.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/complete-multipartite-list-packing.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`CambieBatenburgDaviesKang230301246.existsListPackingGapTwo_true`](https://leanpool.github.io/lean-pool/LeanPool/CompleteMultipartiteListPacking/Solution.html#CambieBatenburgDaviesKang230301246.existsListPackingGapTwo_true) (theorem; a main declaration), declared in [LeanPool/CompleteMultipartiteListPacking/Solution.lean, line 57](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CompleteMultipartiteListPacking/Solution.lean#L57): “There is a nonempty finite graph whose integral list packing number exceeds its list chromatic number by at least two.” Its source, as the card gives it: “Problem 24 and the 62-vertex witness in https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/blob/a46e0a1102d88a79cae5f1717e2abfce93c6864e/Solution.lean\#L69”
- [`CambieBatenburgDaviesKang230301246.gmdFinGraph_gap_ge_two`](https://leanpool.github.io/lean-pool/LeanPool/CompleteMultipartiteListPacking/Solution.html#CambieBatenburgDaviesKang230301246.gmdFinGraph_gap_ge_two) (theorem; a main declaration), declared in [LeanPool/CompleteMultipartiteListPacking/Solution.lean, line 44](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CompleteMultipartiteListPacking/Solution.lean#L44): “The list packing number of the complete multipartite graph exceeds its list chromatic number by at least two whenever d ≥ 4 and 10d ≤ m + 16.” Its source, as the card gives it: “https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/blob/a46e0a1102d88a79cae5f1717e2abfce93c6864e/Solution.lean\#L56”
- [`CambieBatenburgDaviesKang230301246.gmdFinGraph_isChoosable`](https://leanpool.github.io/lean-pool/LeanPool/CompleteMultipartiteListPacking/Solution.html#CambieBatenburgDaviesKang230301246.gmdFinGraph_isChoosable) (theorem; a main declaration), declared in [LeanPool/CompleteMultipartiteListPacking/Solution.lean, line 34](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CompleteMultipartiteListPacking/Solution.lean#L34): “The complete multipartite graph is (m+d)-choosable when m ≥ 1 and 10d ≤ m+16.” Its source, as the card gives it: “https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/blob/a46e0a1102d88a79cae5f1717e2abfce93c6864e/MultipartiteChoosability.lean\#L1090”
- [`CambieBatenburgDaviesKang230301246.gmdFinGraph_not_isListPackable`](https://leanpool.github.io/lean-pool/LeanPool/CompleteMultipartiteListPacking/Solution.html#CambieBatenburgDaviesKang230301246.gmdFinGraph_not_isListPackable) (theorem; a main declaration), declared in [LeanPool/CompleteMultipartiteListPacking/Solution.lean, line 38](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CompleteMultipartiteListPacking/Solution.lean#L38): “For positive m and d, this graph fails list packing with m+⌈4d/3⌉−1 colors per vertex list.” Its source, as the card gives it: “https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/blob/a46e0a1102d88a79cae5f1717e2abfce93c6864e/MultipartitePacking.lean\#L407”

## Project

- Authors: Linh V. H. Le.
- Source: *Linear Separation Between the List Packing Number and the List Chromatic Number*, [https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/blob/a46e0a1102d88a79cae5f1717e2abfce93c6864e/RESEARCH_NOTE.pdf](https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/blob/a46e0a1102d88a79cae5f1717e2abfce93c6864e/RESEARCH_NOTE.pdf).
- Project repository: [linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24](https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24), at commit [a46e0a11](https://github.com/linh-math-proofs/cambie-batenburg-davies-kang-2303-01246-p24/tree/a46e0a1102d88a79cae5f1717e2abfce93c6864e).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C15, 05C70.
- In Lean Pool: [LeanPool/CompleteMultipartiteListPacking](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CompleteMultipartiteListPacking), from the card [LeanPool/projects/complete-multipartite-list-packing.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/complete-multipartite-list-packing.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/complete-multipartite-list-packing.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/complete-multipartite-list-packing.yaml)
- [Lean Pool at e17b2049: LeanPool/CompleteMultipartiteListPacking](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CompleteMultipartiteListPacking)
