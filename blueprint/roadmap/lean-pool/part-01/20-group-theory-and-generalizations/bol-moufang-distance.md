---
declaration: theorem
origin: cited
lean: BolDistance.leftBol_not_quadratic, BolDistance.rightBol_not_quadratic, BolDistance.leftBol_distance_lower_bound, BolDistance.rightBol_distance_lower_bound, BolDistance.inflexible_leftBol_exact_distance, BolDistance.inflexible_rightBol_exact_distance, MoufangDistance.moufang_isomorphic_of_close_tables, MoufangDistance.moufang_quadratic
statement: formalized
proof: formalized
---

# Table distances for finite Bol and Moufang loops

> Answers Drápal's quadraticity question for finite Bol and Moufang loops. Distinct tables on n labels for either Bol convention differ in at least n cells, and nonisomorphic examples of unbounded order attain n, including pairs in which neither loop is flexible. Two Moufang tables differing in d cells are isomorphic whenever 28d < n². The proof uses Hamming distances between translations, averaging over factorizations, and rounding to a bijection.

*Quoted from the card [LeanPool/projects/bol-moufang-distance.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/bol-moufang-distance.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BolDistance.leftBol_not_quadratic`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#BolDistance.leftBol_not_quadratic) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 131](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L131): “No universal positive quadratic isomorphism threshold exists for finite left Bol loops or for their nonassociative subclass.” Its source, as the card gives it: “Corollary after Theorem 2, covering the nonassociative subclass via the inflexible examples.”
- [`BolDistance.rightBol_not_quadratic`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#BolDistance.rightBol_not_quadratic) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 138](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L138): “No universal positive quadratic isomorphism threshold exists for finite right Bol loops or for their nonassociative subclass.” Its source, as the card gives it: “Corollary after Theorem 2, applying Theorem 1 to right Bol loops.”
- [`BolDistance.leftBol_distance_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#BolDistance.leftBol_distance_lower_bound) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 144](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L144): “Distinct left Bol tables on the same finite carrier differ in at least as many entries as the carrier has elements.” Its source, as the card gives it: “Theorem 1 and Section 2.”
- [`BolDistance.rightBol_distance_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#BolDistance.rightBol_distance_lower_bound) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 155](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L155): “The same lower bound holds for right Bol tables.” Its source, as the card gives it: “Theorem 1. Section 2 proves the left Bol bound, and the opposite-operation argument is in Section 3, page 4.”
- [`BolDistance.inflexible_leftBol_exact_distance`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#BolDistance.inflexible_leftBol_exact_distance) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 89](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L89): “At each order n = 2^(m+1) for m ≥ 3, some nonisomorphic left Bol pair differs in exactly n cells and neither operation is flexible or Moufang.” Its source, as the card gives it: “Theorem 1 and Section 3.”
- [`BolDistance.inflexible_rightBol_exact_distance`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#BolDistance.inflexible_rightBol_exact_distance) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 108](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L108): “The same sharp inflexible pairs exist for right Bol loops.” Its source, as the card gives it: “Theorem 1 and the opposite-operation argument at the end of Section 3.”
- [`MoufangDistance.moufang_isomorphic_of_close_tables`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#MoufangDistance.moufang_isomorphic_of_close_tables) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 168](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L168): “Two Moufang tables on a finite carrier of size n are isomorphic if they differ in d cells and 28d < n².” Its source, as the card gives it: “Theorem 2 and Sections 4–5.”
- [`MoufangDistance.moufang_quadratic`](https://leanpool.github.io/lean-pool/LeanPool/BolMoufangDistance/Solution.html#MoufangDistance.moufang_quadratic) (theorem; a main declaration), declared in [LeanPool/BolMoufangDistance/Solution.lean, line 189](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance/Solution.lean#L189): “Finite Moufang loops admit a universal positive quadratic isomorphism threshold.” Its source, as the card gives it: “Theorem 2 and its discussion.”

## Project

- Authors: Yi Taifeng.
- Source: *Table distances for Bol and Moufang loops*, [https://github.com/TaifengYi/Bol-loops-are-not-quadratic/blob/12fb717a2e8781e420aae4b922775b3fb3872cc8/manuscript/bol-moufang-distance.pdf](https://github.com/TaifengYi/Bol-loops-are-not-quadratic/blob/12fb717a2e8781e420aae4b922775b3fb3872cc8/manuscript/bol-moufang-distance.pdf).
- Project repository: [TaifengYi/Bol-loops-are-not-quadratic](https://github.com/TaifengYi/Bol-loops-are-not-quadratic), at commit [12fb717a](https://github.com/TaifengYi/Bol-loops-are-not-quadratic/tree/12fb717a2e8781e420aae4b922775b3fb3872cc8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 20N05.
- In Lean Pool: [LeanPool/BolMoufangDistance](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance), from the card [LeanPool/projects/bol-moufang-distance.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/bol-moufang-distance.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/bol-moufang-distance.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/bol-moufang-distance.yaml)
- [Lean Pool at 96955412: LeanPool/BolMoufangDistance](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BolMoufangDistance)
