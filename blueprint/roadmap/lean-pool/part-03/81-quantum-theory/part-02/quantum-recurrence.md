---
declaration: theorem
origin: cited
lean: C19Recurrence.periodic_quantitative_revival, C19Recurrence.orthogonal_four_revives_eight, C19Recurrence.infinite_overlap_dephases, C19Recurrence.sampled_overlap_tendsto, C19Recurrence.sampled_revival_escapes
statement: formalized
proof: formalized
---

# Quantum recurrence and dephasing on a cubic lattice

> On the free positive-frequency transverse sector of a centered reciprocal two-field cubic- lattice update, finite periodic packets return arbitrarily late at a strictly stable full-band timestep. An explicit bound groups distinct occupied relative phases. One two-mode packet is orthogonal at tick four and revives at tick eight. In infinite volume, continuous spectra dephase at stable steps. At any fixed tick, the conjugated, grid-normalized overlap of periodic samples of the same spectrum converges to the infinite spatial overlap under the stated stability hypotheses.

*Quoted from the card [LeanPool/projects/quantum-recurrence.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/quantum-recurrence.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Recurrence.periodic_quantitative_revival`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumRecurrence/Quantitative.html#C19Recurrence.periodic_quantitative_revival) (theorem; a main declaration), declared in [LeanPool/C19QuantumRecurrence/Quantitative.lean, line 118](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence/Quantitative.lean#L118): “At a strictly stable full-band timestep, for positive q and positive grid size, a unit-spectral-mass packet's overlap comes within 2/q of the reference mode's unit phase at a tick after any prescribed cutoff. The quantitative tick bound counts distinct occupied relative phases.”
- [`C19Recurrence.orthogonal_four_revives_eight`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumRecurrence/Revival.html#C19Recurrence.orthogonal_four_revives_eight) (theorem; a main declaration), declared in [LeanPool/C19QuantumRecurrence/Revival.lean, line 67](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence/Revival.lean#L67): “The same spectral-edge packet has zero overlap at tick four and returns at tick eight up to one common phase.”
- [`C19Recurrence.infinite_overlap_dephases`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumRecurrence/GeneralDephasing.html#C19Recurrence.infinite_overlap_dephases) (theorem; a main declaration), declared in [LeanPool/C19QuantumRecurrence/GeneralDephasing.lean, line 93](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence/GeneralDephasing.lean#L93): “The spatial overlap of every continuous spectrum tends to zero on the infinite lattice at a stable step.”
- [`C19Recurrence.sampled_overlap_tendsto`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumRecurrence/SampledPacket.html#C19Recurrence.sampled_overlap_tendsto) (theorem; a main declaration), declared in [LeanPool/C19QuantumRecurrence/SampledPacket.lean, line 80](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence/SampledPacket.lean#L80): “Under the stable-step and stable-band hypotheses, at each fixed tick the conjugated and grid-normalized overlap of periodic samples tends to the infinite spatial overlap.”
- [`C19Recurrence.sampled_revival_escapes`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumRecurrence/SampledPacket.html#C19Recurrence.sampled_revival_escapes) (theorem; a main declaration), declared in [LeanPool/C19QuantumRecurrence/SampledPacket.lean, line 124](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence/SampledPacket.lean#L124): “Under the stable-step and stable-band hypotheses, for a spectrum with nonzero initial infinite overlap, sufficiently large periodic grids keep the normalized overlap amplitude below 3/4 on each fixed post-dephasing horizon.”

## Project

- Authors: G. D. Partin.
- Source: *LeanQuantumRecurrenceDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanQuantumRecurrenceDerivation](https://github.com/gpartin/LeanQuantumRecurrenceDerivation), at commit [7694e113](https://github.com/gpartin/LeanQuantumRecurrenceDerivation/tree/7694e1138e22cc9a1cb4679e0617f6d92a237369).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81Q05, 39A14.
- In Lean Pool: [LeanPool/C19QuantumRecurrence](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence), from the card [LeanPool/projects/quantum-recurrence.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/quantum-recurrence.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/quantum-recurrence.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/quantum-recurrence.yaml)
- [Lean Pool at e17b2049: LeanPool/C19QuantumRecurrence](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumRecurrence)
