---
declaration: theorem
origin: cited
lean: DegreeBox.finite_isometry, DegreeBox.mixed_isometry, DegreeBox.first_disconnection, DegreeBox.layer_consequences, DegreeBox.Figure.figure_one
statement: formalized
proof: formalized
---

# Switch distances and the first disconnected layer in integer boxes

> A switch moves a unit around a simple four-cycle. We characterize when every degree-preserving change of a loopless multigraph admits a shortest unrestricted switch sequence respecting all edge bounds. For finite boxes we also determine the least full discrepancy of any disconnected pair. A six-vertex example shows how the common edges can affect reachability while the signed difference stays the same.

*Quoted from the card [LeanPool/projects/degree-fibre-switches.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/degree-fibre-switches.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`DegreeBox.finite_isometry`](https://leanpool.github.io/lean-pool/LeanPool/DegreeFibreSwitches/IsoFinite.html#DegreeBox.finite_isometry) (theorem; a main declaration), declared in [LeanPool/DegreeFibreSwitches/IsoFinite.lean, line 52](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches/IsoFinite.lean#L52): “In a finite box, connectivity of every labelled degree fibre is equivalent to attaining the unrestricted switch distance for every equal-degree pair. This distance is half the full discrepancy minus the maximum number of alternating closed trails in a partition of the difference. The equivalent cycle and odd-trail tests are unchanged by capping residual widths at two.” Its source, as the card gives it: “https://github.com/Ranbaixin/degree-fibre-switches/blob/684774d1f8b96139e5ce5180602fb509eaecc5d9/IsoFinite.lean\#L46-L53”
- [`DegreeBox.mixed_isometry`](https://leanpool.github.io/lean-pool/LeanPool/DegreeFibreSwitches/IsoMixed.html#DegreeBox.mixed_isometry) (theorem; a main declaration), declared in [LeanPool/DegreeFibreSwitches/IsoMixed.lean, line 95](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches/IsoMixed.lean#L95): “When some or all upper bounds may be infinite, every degree fibre satisfies the unrestricted distance formula exactly when the cycle and odd-trail tests hold for every common finite replacement of infinite widths by an integer at least two. Equivalently, test once with all residual widths capped at two.” Its source, as the card gives it: “https://github.com/Ranbaixin/degree-fibre-switches/blob/684774d1f8b96139e5ce5180602fb509eaecc5d9/IsoMixed.lean\#L89-L98”
- [`DegreeBox.first_disconnection`](https://leanpool.github.io/lean-pool/LeanPool/DegreeFibreSwitches/BoxFinal.html#DegreeBox.first_disconnection) (theorem; a main declaration), declared in [LeanPool/DegreeFibreSwitches/BoxFinal.lean, line 30](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches/BoxFinal.lean#L30): “For any natural budget k, some finite-box degree fibre has a disconnected pair of full discrepancy at most k if and only if an obstruction has total length at most k. An obstruction is a simple even cycle of length at least six without an odd-distance chord, or two odd closed trails meeting only at their root with no support edge joining their nonroot vertices. The trails use widths capped at two.” Its source, as the card gives it: “https://github.com/Ranbaixin/degree-fibre-switches/blob/684774d1f8b96139e5ce5180602fb509eaecc5d9/BoxFinal.lean\#L24-L32”
- [`DegreeBox.layer_consequences`](https://leanpool.github.io/lean-pool/LeanPool/DegreeFibreSwitches/BoxFinal.html#DegreeBox.layer_consequences) (theorem; a main declaration), declared in [LeanPool/DegreeFibreSwitches/BoxFinal.lean, line 42](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches/BoxFinal.lean#L42): “In a finite box, every degree fibre is connected exactly when no obstruction exists. The least full discrepancy of a disconnected equal-degree pair, if finite, is even and at least six. Capping widths at two preserves every threshold. Widening them without changing the positive support cannot increase this minimum.” Its source, as the card gives it: “https://github.com/Ranbaixin/degree-fibre-switches/blob/684774d1f8b96139e5ce5180602fb509eaecc5d9/BoxFinal.lean\#L36-L66”
- [`DegreeBox.Figure.figure_one`](https://leanpool.github.io/lean-pool/LeanPool/DegreeFibreSwitches/BoxRepair.html#DegreeBox.Figure.figure_one) (theorem; a main declaration), declared in [LeanPool/DegreeFibreSwitches/BoxRepair.lean, line 19](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches/BoxRepair.lean#L19): “In the six-label octahedral box with unit capacities, both pairs have full discrepancy six and the two states in each pair have equal labelled degrees. Three legal switches join the states with the printed common edges. Replacing those edges by the saturated triangle gives a disconnected pair.” Its source, as the card gives it: “https://github.com/Ranbaixin/degree-fibre-switches/blob/684774d1f8b96139e5ce5180602fb509eaecc5d9/BoxRepair.lean\#L13-L22”

## Project

- Authors: Ran Baixin.
- Source: *Switch distances and the first disconnected layer in integer boxes*.
- Project repository: [Ranbaixin/degree-fibre-switches](https://github.com/Ranbaixin/degree-fibre-switches), at commit [684774d1](https://github.com/Ranbaixin/degree-fibre-switches/tree/684774d1f8b96139e5ce5180602fb509eaecc5d9).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C07, 05C38.
- In Lean Pool: [LeanPool/DegreeFibreSwitches](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches), from the card [LeanPool/projects/degree-fibre-switches.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/degree-fibre-switches.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/degree-fibre-switches.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/degree-fibre-switches.yaml)
- [Lean Pool at e17b2049: LeanPool/DegreeFibreSwitches](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DegreeFibreSwitches)
