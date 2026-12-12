---
declaration: theorem
origin: cited
lean: DTW.isLeast_table, DTW.lbKeoghRegion_le_dtwRegion, DTW.lbKim_le_dtw, DTW.dtwFast_eq_table
statement: formalized
proof: formalized
---

# Dynamic time warping

> Formalizes warping paths, the dynamic programming recurrence over ordered additive commutative monoids, arbitrary region constraints, and lower bounds used in time-series search. A row-by-row executable algorithm is proved equal to the specification.

*Quoted from the card [LeanPool/projects/dynamic-time-warping.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/dynamic-time-warping.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`DTW.isLeast_table`](https://leanpool.github.io/lean-pool/LeanPool/DynamicTimeWarping/Recurrence.html#DTW.isLeast_table) (theorem; a main declaration), declared in [LeanPool/DynamicTimeWarping/Recurrence.lean, line 182](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DynamicTimeWarping/Recurrence.lean#L182): “The dynamic programming recurrence attains the least cost among warping paths for cell costs in a linearly ordered additive commutative monoid with monotone addition.” Its source, as the card gives it: “Maruthachalam, arXiv:2611.41065v1, Theorem 2.”
- [`DTW.lbKeoghRegion_le_dtwRegion`](https://leanpool.github.io/lean-pool/LeanPool/DynamicTimeWarping/LBKeogh.html#DTW.lbKeoghRegion_le_dtwRegion) (theorem; a main declaration), declared in [LeanPool/DynamicTimeWarping/LBKeogh.lean, line 138](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DynamicTimeWarping/LBKeogh.lean#L138): “The envelope lower bound holds for any admissible region and for sequences of unequal lengths when local cost is a function of absolute difference that is nonnegative and nondecreasing on nonnegative inputs.” Its source, as the card gives it: “Maruthachalam, arXiv:2611.41065v1, Theorem 8.”
- [`DTW.lbKim_le_dtw`](https://leanpool.github.io/lean-pool/LeanPool/DynamicTimeWarping/LBKim.html#DTW.lbKim_le_dtw) (theorem; a main declaration), declared in [LeanPool/DynamicTimeWarping/LBKim.lean, line 152](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DynamicTimeWarping/LBKim.lean#L152): “For real sequences and local cost f of the absolute difference, with f nonnegative and nondecreasing on nonnegative inputs, the maximum cost among the corresponding first elements, last elements, maxima, and minima is a lower bound for dynamic time warping.” Its source, as the card gives it: “Maruthachalam, arXiv:2611.41065v1, Theorem 7(2).”
- [`DTW.dtwFast_eq_table`](https://leanpool.github.io/lean-pool/LeanPool/DynamicTimeWarping/Fast.html#DTW.dtwFast_eq_table) (theorem; a main declaration), declared in [LeanPool/DynamicTimeWarping/Fast.lean, line 118](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DynamicTimeWarping/Fast.lean#L118): “The executable row-by-row computation returns the recurrence value.” Its source, as the card gives it: “Maruthachalam, arXiv:2611.41065v1, section 7.”

## Project

- Authors: Srihari Maruthachalam.
- Source: *A Machine-Checked Theory of Dynamic Time Warping in Lean 4*, [arXiv:2611.41065v1](https://arxiv.org/abs/2611.41065v1).
- Project repository: [harimaruthachalam/dtw-lean](https://github.com/harimaruthachalam/dtw-lean), at commit [a2b27a4d](https://github.com/harimaruthachalam/dtw-lean/tree/a2b27a4d28965858c655494963467ed94922ec1a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 68Q25, 62M10.
- In Lean Pool: [LeanPool/DynamicTimeWarping](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DynamicTimeWarping), from the card [LeanPool/projects/dynamic-time-warping.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/dynamic-time-warping.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/dynamic-time-warping.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/dynamic-time-warping.yaml)
- [Lean Pool at 96955412: LeanPool/DynamicTimeWarping](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DynamicTimeWarping)
