---
declaration: theorem
origin: cited
lean: C19Pulse.Station.CircularSector.Pulse.VersionOne.observedFamily, C19Pulse.Station.CircularSector.Pulse.VersionOne.fixedExample, C19Pulse.Station.CircularSector.Pulse.VersionOne.control, C19Pulse.Station.CircularSector.Pulse.VersionOne.selectedFit, C19Pulse.Station.CircularSector.Pulse.Forward.sameSharesOppositeRates, C19Pulse.Station.FacePickup.noDecoder, C19Pulse.Station.FacePickup.Receiver.material_measurement
statement: formalized
proof: formalized
---

# Ordered phase shifts and endpoint rate comparisons in a cubic lattice

> A freely evolving axial C19 lattice gives two ordered positive pulse phase shifts relative to material clocks for every load in a prepared interval. At the lower endpoint the earlier mean normalized frequency deficit rate is strictly below the recent rate; at the upper endpoint the recent rate is at most the earlier rate. A separate preparation chosen for a 6/19 target gives a unique fit to the specified flat two-interval comparison. The model does not select that target. The action variation gives the centered update. The forward face and edge shares agree at all three stations for the admitted loads, including both endpoints. In a separate face-current family, two-layer readings do not determine frequency in general, while a later coherent sample recovers it for the calibrated family.

*Quoted from the card [LeanPool/projects/c19-pulse.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-pulse.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Pulse.Station.CircularSector.Pulse.VersionOne.observedFamily`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/Comparison.html#C19Pulse.Station.CircularSector.Pulse.VersionOne.observedFamily) (theorem; a main declaration), declared in [LeanPool/C19Pulse/Comparison.lean, line 205](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/Comparison.lean#L205): “All admitted loads give ordered positive helix shifts relative to material beats.”
- [`C19Pulse.Station.CircularSector.Pulse.VersionOne.fixedExample`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/Comparison.html#C19Pulse.Station.CircularSector.Pulse.VersionOne.fixedExample) (theorem; a main declaration), declared in [LeanPool/C19Pulse/Comparison.lean, line 226](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/Comparison.lean#L226): “At the lower endpoint the positive earlier mean deficit rate is at most 95 percent of the recent mean deficit rate.”
- [`C19Pulse.Station.CircularSector.Pulse.VersionOne.control`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/Comparison.html#C19Pulse.Station.CircularSector.Pulse.VersionOne.control) (theorem; a main declaration), declared in [LeanPool/C19Pulse/Comparison.lean, line 241](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/Comparison.lean#L241): “At the upper endpoint the recent mean deficit rate is at most the earlier one.”
- [`C19Pulse.Station.CircularSector.Pulse.VersionOne.selectedFit`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/Comparison.html#C19Pulse.Station.CircularSector.Pulse.VersionOne.selectedFit) (theorem; a main declaration), declared in [LeanPool/C19Pulse/Comparison.lean, line 252](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/Comparison.lean#L252): “A preparation selected for a 6/19 target has this unique fitting matter fraction under the specified flat comparison.”
- [`C19Pulse.Station.CircularSector.Pulse.Forward.sameSharesOppositeRates`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/PulseForward.html#C19Pulse.Station.CircularSector.Pulse.Forward.sameSharesOppositeRates) (theorem; a main declaration), declared in [LeanPool/C19Pulse/PulseForward.lean, line 93](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/PulseForward.lean#L93): “Every admitted load has the same forward face and edge split at the three stations. At load 1/16 the earlier rate is strictly below the recent rate; at load 1/3 the recent rate is at most the earlier rate. Source: [pinned extension proof map\](https://github.com/gpartin/LeanDarkEnergyDerivation/blob/5784648612342c54cf701dff215f066fd07ae6b1/ACTION_BRIDGE.md).”
- [`C19Pulse.Station.FacePickup.noDecoder`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/FaceTest.html#C19Pulse.Station.FacePickup.noDecoder) (theorem; a main declaration), declared in [LeanPool/C19Pulse/FaceTest.lean, line 315](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/FaceTest.lean#L315): “The specified simultaneous two-layer readings cannot determine the frequency on all illuminated counted pairs. Source: [pinned extension proof map\](https://github.com/gpartin/LeanDarkEnergyDerivation/blob/5784648612342c54cf701dff215f066fd07ae6b1/ACTION_BRIDGE.md).”
- [`C19Pulse.Station.FacePickup.Receiver.material_measurement`](https://leanpool.github.io/lean-pool/LeanPool/C19Pulse/Receiver.html#C19Pulse.Station.FacePickup.Receiver.material_measurement) (theorem; a main declaration), declared in [LeanPool/C19Pulse/Receiver.lean, line 275](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse/Receiver.lean#L275): “For material loading 1/16 and optical radius sqrt(722/5), the launch multiplier lies in the fourth quadrant and has squared norm 10/9. Adding the coherent layer-3 transverse matter sample at the origin of the same free history recovers the multiplier and frequency despite a common unit phase. Source: [pinned extension proof map\](https://github.com/gpartin/LeanDarkEnergyDerivation/blob/5784648612342c54cf701dff215f066fd07ae6b1/ACTION_BRIDGE.md).”

## Project

- Authors: G. D. Partin.
- Source: *C19Fields v1.0.0 — Finite phase shifts and apparent acceleration in a prepared v40.5 lattice* by G. D. Partin, [https://github.com/gpartin/LeanDarkEnergyDerivation/blob/5784648612342c54cf701dff215f066fd07ae6b1/README.md](https://github.com/gpartin/LeanDarkEnergyDerivation/blob/5784648612342c54cf701dff215f066fd07ae6b1/README.md).
- Project repository: [gpartin/LeanDarkEnergyDerivation](https://github.com/gpartin/LeanDarkEnergyDerivation), at commit [57846486](https://github.com/gpartin/LeanDarkEnergyDerivation/tree/5784648612342c54cf701dff215f066fd07ae6b1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “G. D. Partin directed the research and selected the framework. AI produced most of the Lean proofs and the port.”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 39A12, 65M06.
- In Lean Pool: [LeanPool/C19Pulse](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse), from the card [LeanPool/projects/c19-pulse.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-pulse.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/c19-pulse.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-pulse.yaml)
- [Lean Pool at 51313807: LeanPool/C19Pulse](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pulse)
