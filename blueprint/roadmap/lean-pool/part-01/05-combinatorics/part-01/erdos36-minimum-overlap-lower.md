---
declaration: theorem
origin: cited
lean: minOverlap_lower_bound, Erdos36.erdos_36_lower_liminf, Erdos36.erdos_36_lower_exists
statement: formalized
proof: formalized
---

# A finite lower bound for Erdős’s minimum-overlap problem

> In every balanced partition of {1,…,2N} with positive N, some integer difference is attained by at least 0.380580 N ordered pairs across the parts. The proof uses discrete-to-continuous correlation, kernel-checked Chebyshev and trigonometric certificates, and a variance inequality.

*Quoted from the card [LeanPool/projects/erdos36-minimum-overlap-lower.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/erdos36-minimum-overlap-lower.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`minOverlap_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/Erdos36LowerBound.html#minOverlap_lower_bound) (theorem; a main declaration), declared in [LeanPool/Erdos36LowerBound.lean, line 82](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos36LowerBound.lean#L82): “For every positive natural number N, the minimum over balanced partitions of the maximum overlap, divided by N, is at least 38058/100000.” Its source, as the card gives it: “Umaru, Zenodo v1.0.0 repository deposit, README Theorem 1; upstream Erdos36LowerBound.lean.”
- [`Erdos36.erdos_36_lower_liminf`](https://leanpool.github.io/lean-pool/LeanPool/Erdos36LowerBound.html#Erdos36.erdos_36_lower_liminf) (theorem; a main declaration), declared in [LeanPool/Erdos36LowerBound.lean, line 93](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos36LowerBound.lean#L93): “The lower limit of the normalized finite minimum overlaps is at least 38058/100000.” Its source, as the card gives it: “Umaru, Zenodo v1.0.0 repository deposit, README Corollary 2; upstream Erdos36LowerBound.lean.”
- [`Erdos36.erdos_36_lower_exists`](https://leanpool.github.io/lean-pool/LeanPool/Erdos36LowerBound.html#Erdos36.erdos_36_lower_exists) (theorem; a main declaration), declared in [LeanPool/Erdos36LowerBound.lean, line 116](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos36LowerBound.lean#L116): “There is a real number strictly larger than 0.38055470 that lower-bounds this lower limit.” Its source, as the card gives it: “Umaru, Zenodo v1.0.0 repository deposit, README headline theorem erdos_36_lower_exists.”

## Project

- Authors: Nakamoto Umaru.
- Source: *A Certified Lower Bound of 0.380580 for Erdős's Minimum Overlap Problem*, [doi:10.5281/zenodo.24859697](https://doi.org/10.5281/zenodo.24859697).
- Project repository: [hhmm-umr/erdos-36-lower-bound](https://github.com/hhmm-umr/erdos-36-lower-bound), at commit [f6e6945f](https://github.com/hhmm-umr/erdos-36-lower-bound/tree/f6e6945ff01d8a3170f05c0c16c5d9737f861df8).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 05D99, 11B75, 42A05.
- In Lean Pool: [LeanPool/Erdos36LowerBound](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos36LowerBound), from the card [LeanPool/projects/erdos36-minimum-overlap-lower.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/erdos36-minimum-overlap-lower.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/erdos36-minimum-overlap-lower.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/erdos36-minimum-overlap-lower.yaml)
- [Lean Pool at 96955412: LeanPool/Erdos36LowerBound](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Erdos36LowerBound)
