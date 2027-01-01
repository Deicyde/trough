---
declaration: theorem
origin: cited
lean: C19Wigner.wigner_closed_native_tick, C19Wigner.native_wigner_packet_converges, C19Wigner.native_wigner_sampled_shear, C19Wigner.phaseSpaceInner_wigner_spatial, C19Wigner.phaseSpace_reversal, C19Wigner.native_wigner_overlap_conserved, C19Wigner.native_two_mode_negativity
statement: formalized
proof: formalized
---

# Wigner transport and interference on a cubic lattice

> Positive-frequency packets of the linearized free transverse update on odd periodic cubic grids obey a closed Wigner step at a stable timestep. The Wigner readout has exact position and momentum marginals. At a fixed stable timestep, finite bands converge uniformly on bounded slow-time intervals to the streaming packet, the Wigner overlap is conserved, the phase step is reversible, and an explicit two-mode family has a negative Wigner value at every tick.

*Quoted from the card [LeanPool/projects/periodic-wigner-transport.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/periodic-wigner-transport.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Wigner.wigner_closed_native_tick`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/Closure.html#C19Wigner.wigner_closed_native_tick) (theorem; a main declaration), declared in [LeanPool/C19Wigner/Closure.lean, line 59](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/Closure.lean#L59): “At a stable timestep, the exact one-tick Wigner update uses only the current phase-space readout for a positive-frequency packet whose paired transverse layers arise from the same mode amplitudes.”
- [`C19Wigner.native_wigner_packet_converges`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/PacketGrid.html#C19Wigner.native_wigner_packet_converges) (theorem; a main declaration), declared in [LeanPool/C19Wigner/PacketGrid.lean, line 241](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/PacketGrid.lean#L241): “At a fixed stable native timestep, a fixed finite band converges uniformly on bounded slow-time intervals at actual lattice ticks.”
- [`C19Wigner.native_wigner_sampled_shear`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/PacketGrid.html#C19Wigner.native_wigner_sampled_shear) (theorem; a main declaration), declared in [LeanPool/C19Wigner/PacketGrid.lean, line 327](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/PacketGrid.lean#L327): “At a stable native timestep, an alias-free channel is compared with the translated packet sampled in real coordinates.”
- [`C19Wigner.phaseSpaceInner_wigner_spatial`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/Overlap.html#C19Wigner.phaseSpaceInner_wigner_spatial) (theorem; a main declaration), declared in [LeanPool/C19Wigner/Overlap.lean, line 78](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/Overlap.lean#L78): “The normalized Wigner overlap equals the squared spatial overlap of the two matter-wave components.”
- [`C19Wigner.phaseSpace_reversal`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/Overlap.html#C19Wigner.phaseSpace_reversal) (theorem; a main declaration), declared in [LeanPool/C19Wigner/Overlap.lean, line 97](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/Overlap.lean#L97): “At a stable native timestep, conjugating the beat phase gives a two-sided inverse on synthesized readouts.”
- [`C19Wigner.native_wigner_overlap_conserved`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/Overlap.html#C19Wigner.native_wigner_overlap_conserved) (theorem; a main declaration), declared in [LeanPool/C19Wigner/Overlap.lean, line 131](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/Overlap.lean#L131): “At a stable native timestep, the squared overlap is conserved during native tick evolution.”
- [`C19Wigner.native_two_mode_negativity`](https://leanpool.github.io/lean-pool/LeanPool/C19Wigner/Negativity.html#C19Wigner.native_two_mode_negativity) (theorem; a main declaration), declared in [LeanPool/C19Wigner/Negativity.lean, line 107](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner/Negativity.lean#L107): “At a stable native timestep, two distinct occupied modes force a strictly negative Wigner value at every tick while both marginals are nonnegative.”

## Project

- Authors: G. D. Partin.
- Source: *LeanWignerDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanWignerDerivation](https://github.com/gpartin/LeanWignerDerivation), at commit [85913c37](https://github.com/gpartin/LeanWignerDerivation/tree/85913c3715a2ef8f3e4dcc72bae81f32d5b13ca2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81Q05, 39A14.
- In Lean Pool: [LeanPool/C19Wigner](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner), from the card [LeanPool/projects/periodic-wigner-transport.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/periodic-wigner-transport.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/periodic-wigner-transport.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/periodic-wigner-transport.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Wigner](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Wigner)
