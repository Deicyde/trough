---
declaration: theorem
origin: cited
lean: ReinhardtChallenge.octagon_density, ReinhardtChallenge.reinhardt, ReinhardtChallenge.reinhardt_equality, SmoothedOctagon.reinhardt_cost
statement: formalized
proof: formalized
---

# The Reinhardt conjecture and its equality case

> Proves that the smoothed octagon minimizes the supremal packing density among centrally symmetric planar convex disks, and classifies all minimizers as its invertible affine images. The proof establishes the geometric reduction to Hales's optimal control problem, the lower bound for admissible trajectories, and the comparison of all switch patterns.

*Quoted from the card [LeanPool/projects/reinhardt-smoothed-octagon.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/reinhardt-smoothed-octagon.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ReinhardtChallenge.octagon_density`](https://leanpool.github.io/lean-pool/LeanPool/SmoothedOctagon.html#ReinhardtChallenge.octagon_density) (theorem; a main declaration), declared in [LeanPool/SmoothedOctagon.lean, line 151](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SmoothedOctagon.lean#L151): “The smoothed octagon is a centrally symmetric planar convex disk whose supremal packing density is (8 − 4√2 − log 2)/(2√2 − 1).” Its source, as the card gives it: “Vu-Le, Palomar entry PALOMAR-2026-11-09-000008, octagon_density.”
- [`ReinhardtChallenge.reinhardt`](https://leanpool.github.io/lean-pool/LeanPool/SmoothedOctagon.html#ReinhardtChallenge.reinhardt) (theorem; a main declaration), declared in [LeanPool/SmoothedOctagon.lean, line 159](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SmoothedOctagon.lean#L159): “The supremal packing density of every centrally symmetric planar convex disk is at least (8 − 4√2 − log 2)/(2√2 − 1).” Its source, as the card gives it: “Vu-Le, Palomar entry PALOMAR-2026-11-09-000008, reinhardt.”
- [`ReinhardtChallenge.reinhardt_equality`](https://leanpool.github.io/lean-pool/LeanPool/SmoothedOctagon.html#ReinhardtChallenge.reinhardt_equality) (theorem; a main declaration), declared in [LeanPool/SmoothedOctagon.lean, line 173](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SmoothedOctagon.lean#L173): “A centrally symmetric planar convex disk attains that bound exactly when it is an invertible affine image of the smoothed octagon.” Its source, as the card gives it: “Vu-Le, Palomar entry PALOMAR-2026-11-09-000008, reinhardt_equality.”
- [`SmoothedOctagon.reinhardt_cost`](https://leanpool.github.io/lean-pool/LeanPool/SmoothedOctagon.html#SmoothedOctagon.reinhardt_cost) (theorem; a main declaration), declared in [LeanPool/SmoothedOctagon.lean, line 122](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SmoothedOctagon.lean#L122): “Every state trajectory of Hales's control problem that starts at the identity, ends at the prescribed rotation R, and has terminal state R⁻¹ X(0) R has cost at least √12 times the smoothed-octagon density.” Its source, as the card gives it: “Vu-Le, SmoothedOctagon.lean, reinhardt_cost. For the control formulation, see Hales and Vajjha, Packings of Smoothed Polygons, arXiv:2405.04331.”

## Project

- Authors: The-Anh Vu-Le.
- Source: *The Reinhardt conjecture, formalized in Lean 4*.
- Project repository: [vltanh/lean4-smoothed-octagon](https://github.com/vltanh/lean4-smoothed-octagon), at commit [af448b53](https://github.com/vltanh/lean4-smoothed-octagon/tree/af448b5312461133ff60bb3e1c2834e09fda7161).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52C17, 52A10, 49K15.
- In Lean Pool: [LeanPool/SmoothedOctagon](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SmoothedOctagon), from the card [LeanPool/projects/reinhardt-smoothed-octagon.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/reinhardt-smoothed-octagon.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/reinhardt-smoothed-octagon.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/reinhardt-smoothed-octagon.yaml)
- [Lean Pool at 96955412: LeanPool/SmoothedOctagon](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SmoothedOctagon)
