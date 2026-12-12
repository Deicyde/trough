---
declaration: theorem
origin: cited
lean: AxQM.State.isGreatest_norm_overlap_purification, AxQM.holevo_bound, AxQM.State.reliablyCompressible_iff_vonNeumannEntropy_lt, AxQM.channelHolevoChi_eq_productStateCapacity
statement: formalized
proof: formalized
---

# Finite-dimensional quantum information

> Develops finite-dimensional quantum states, composite systems, measurements and circuits. Formal results include Uhlmann's fidelity characterization, the Holevo bound, Schumacher compression away from the entropy threshold, and a product-state capacity equality for arbitrary state maps.

*Quoted from the card [LeanPool/projects/axqm.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/axqm.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`AxQM.State.isGreatest_norm_overlap_purification`](https://leanpool.github.io/lean-pool/LeanPool/AxQM/NC/Ch9/Theorem4.html#AxQM.State.isGreatest_norm_overlap_purification) (theorem; a main declaration), declared in [LeanPool/AxQM/NC/Ch9/Theorem4.lean, line 91](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AxQM/NC/Ch9/Theorem4.lean#L91): “The fidelity of two states is the greatest absolute overlap of two purifications on the system tensored with a copy of itself.” Its source, as the card gives it: “Nielsen and Chuang, Quantum Computation and Quantum Information, tenth-anniversary edition, Theorem 9.4.”
- [`AxQM.holevo_bound`](https://leanpool.github.io/lean-pool/LeanPool/AxQM/NC/Ch12/Theorem1.html#AxQM.holevo_bound) (theorem; a main declaration), declared in [LeanPool/AxQM/NC/Ch12/Theorem1.lean, line 85](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AxQM/NC/Ch12/Theorem1.lean#L85): “For a finite ensemble measured by a finite-outcome measurement, the classical mutual information between the label and the outcome is bounded by the entropy of the mixed state minus the mean entropy of the ensemble states.” Its source, as the card gives it: “Nielsen and Chuang, Quantum Computation and Quantum Information, tenth-anniversary edition, Theorem 12.1.”
- [`AxQM.State.reliablyCompressible_iff_vonNeumannEntropy_lt`](https://leanpool.github.io/lean-pool/LeanPool/AxQM/NC/Ch12/Theorem6.html#AxQM.State.reliablyCompressible_iff_vonNeumannEntropy_lt) (theorem; a main declaration), declared in [LeanPool/AxQM/NC/Ch12/Theorem6.lean, line 109](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AxQM/NC/Ch12/Theorem6.lean#L109): “At a nonnegative rate away from the entropy threshold, an independent and identically distributed quantum source is reliably compressible exactly when the rate, converted from qubits to nats, exceeds the source's von Neumann entropy.” Its source, as the card gives it: “Nielsen and Chuang, Quantum Computation and Quantum Information, tenth-anniversary edition, Theorem 12.6.”
- [`AxQM.channelHolevoChi_eq_productStateCapacity`](https://leanpool.github.io/lean-pool/LeanPool/AxQM/NC/Ch12/Theorem8.html#AxQM.channelHolevoChi_eq_productStateCapacity) (theorem; a main declaration), declared in [LeanPool/AxQM/NC/Ch12/Theorem8.lean, line 544](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AxQM/NC/Ch12/Theorem8.lean#L544): “For an arbitrary state map on a finite-dimensional system admitting a state, the supremal Holevo information of the output ensembles equals the capacity for independent uses with product-state inputs and joint decoding.” Its source, as the card gives it: “Extends Nielsen and Chuang, Quantum Computation and Quantum Information, tenth-anniversary edition, Theorem 12.8, from trace-preserving quantum operations to arbitrary state maps. For quantum channels, holevoChi_comp_eq_of_isChannel gives the per-ensemble equality with equation (12.71).”

## Project

- Authors: Weichen Winston Yin, Frank H. L. Koppens.
- Source: *Autonomous formalisation of finite-dimensional quantum mechanics grounded in axiomatic foundations*, [arXiv:2612.02353](https://arxiv.org/abs/2612.02353).
- Project repository: [Axiomatic-AI/AxQMLib](https://github.com/Axiomatic-AI/AxQMLib), at commit [1bc36021](https://github.com/Axiomatic-AI/AxQMLib/tree/1bc3602193961227cad4f5fd3ae794fb584c05b6).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P45, 81P68, 94A17.
- In Lean Pool: [LeanPool/AxQM](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AxQM), from the card [LeanPool/projects/axqm.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/axqm.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/axqm.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/axqm.yaml)
- [Lean Pool at 96955412: LeanPool/AxQM](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AxQM)
