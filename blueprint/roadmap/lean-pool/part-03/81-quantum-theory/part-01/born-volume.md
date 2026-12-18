---
declaration: theorem
origin: cited
lean: BornVolume.born_vector_uniform_of_invariant, BornVolume.born_weight_eq_measure_cell, BornVolume.born_weight_eq_measure_apexCell, BornVolume.born_frequencies_tendsto_born_weights
statement: formalized
proof: formalized
---

# Born weights for unitarily invariant random pure states

> Constructs the unique unitarily invariant probability measure on finite-dimensional complex projective space and computes the law of the squared coordinate moduli. In free coordinates the law is normalized Lebesgue measure on the open probability simplex. It gives the measures of simplex cells determined by a unit vector and the almost-sure limit of their sample frequencies for pairwise independent states. Fubini–Study measure here means the invariant probability measure obtained from Haar measure on the unitary group.

*Quoted from the card [LeanPool/projects/born-volume.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/born-volume.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BornVolume.born_vector_uniform_of_invariant`](https://leanpool.github.io/lean-pool/LeanPool/BornVolume/Volume/BornWeight.html#BornVolume.born_vector_uniform_of_invariant) (theorem; a main declaration), declared in [LeanPool/BornVolume/Volume/BornWeight.lean, line 109](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BornVolume/Volume/BornWeight.lean#L109): “The squared coordinate moduli of a random ray drawn from a unitarily invariant probability measure have the uniform simplex law, with density M! in M free coordinates.” Its source, as the card gives it: “Życzkowski and Sommers, arXiv:quant-ph/0012101, Section II and Appendix A, for the flat Dirichlet law of normalized squared complex Gaussian coordinates. Blore states and proves the version for every unitarily invariant measure at https://github.com/zblore/born-volume-lean/blob/f010a36f123a02b04c9fa52bc0a7fb1a4188ef99/BornVolumeLean/Volume/BornWeight.lean\#L106-L119”
- [`BornVolume.born_weight_eq_measure_cell`](https://leanpool.github.io/lean-pool/LeanPool/BornVolume/Volume/BornWeight.html#BornVolume.born_weight_eq_measure_cell) (theorem; a main declaration), declared in [LeanPool/BornVolume/Volume/BornWeight.lean, line 65](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BornVolume/Volume/BornWeight.lean#L65): “The set of rays whose free coordinates lie in the open simplex coned from a unit vector's Born vector opposite vertex i among the free-coordinate vertices has invariant measure equal to the squared modulus of the unit vector's coordinate i.” Its source, as the card gives it: “Blore's coordinate replacement map and measure formula at https://github.com/zblore/born-volume-lean/blob/f010a36f123a02b04c9fa52bc0a7fb1a4188ef99/BornVolumeLean/Volume/BornWeight.lean\#L62-L75”
- [`BornVolume.born_weight_eq_measure_apexCell`](https://leanpool.github.io/lean-pool/LeanPool/BornVolume/Volume/BornWeight.html#BornVolume.born_weight_eq_measure_apexCell) (theorem; a main declaration), declared in [LeanPool/BornVolume/Volume/BornWeight.lean, line 82](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BornVolume/Volume/BornWeight.lean#L82): “The analogous cell opposite the remaining simplex vertex has invariant measure equal to the squared modulus of the unit vector's last coordinate.” Its source, as the card gives it: “Blore's affine map and measure formula for the remaining cell at https://github.com/zblore/born-volume-lean/blob/f010a36f123a02b04c9fa52bc0a7fb1a4188ef99/BornVolumeLean/Volume/BornWeight.lean\#L79-L91”
- [`BornVolume.born_frequencies_tendsto_born_weights`](https://leanpool.github.io/lean-pool/LeanPool/BornVolume/Volume/BornFrequency.html#BornVolume.born_frequencies_tendsto_born_weights) (theorem; a main declaration), declared in [LeanPool/BornVolume/Volume/BornFrequency.lean, line 159](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BornVolume/Volume/BornFrequency.lean#L159): “For measurable pairwise independent states with the invariant law, almost surely the empirical frequency of each of the cells determined by a fixed unit vector converges to the corresponding squared coordinate modulus.” Its source, as the card gives it: “Blore's indicator-frequency limit using Mathlib's pairwise independent strong law at https://github.com/zblore/born-volume-lean/blob/f010a36f123a02b04c9fa52bc0a7fb1a4188ef99/BornVolumeLean/Volume/BornFrequency.lean\#L156-L185”

## Project

- Authors: Zayn Blore.
- Source: *Born weights are Fubini–Study volumes, in Lean*.
- Project repository: [zblore/born-volume-lean](https://github.com/zblore/born-volume-lean), at commit [f010a36f](https://github.com/zblore/born-volume-lean/tree/f010a36f123a02b04c9fa52bc0a7fb1a4188ef99).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P45, 60D05, 58D19.
- In Lean Pool: [LeanPool/BornVolume](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BornVolume), from the card [LeanPool/projects/born-volume.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/born-volume.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/born-volume.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/born-volume.yaml)
- [Lean Pool at 8288221d: LeanPool/BornVolume](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BornVolume)
