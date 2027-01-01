---
declaration: theorem
origin: cited
lean: Tunneling.transmission_pow_bounds, Tunneling.row_transmission_bound, Tunneling.sharp_lead_obstruction
statement: formalized
proof: formalized
---

# Finite lattice transmission and a static barrier obstruction

> For a finite scalar strip with identical exterior leads, the conserved current gives positive transmission and exponential width bounds. The reciprocal two-field planar update gives a separate exact obstruction. Matching a homogeneous outgoing harmonic solution on two adjacent planes forces a nonvanishing static axial regulator to be homogeneous everywhere. Transmission on a single freely evolving barrier history remains open.

*Quoted from the card [LeanPool/projects/c19-tunneling.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-tunneling.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Tunneling.transmission_pow_bounds`](https://leanpool.github.io/lean-pool/LeanPool/C19Tunneling/Decay.html#Tunneling.transmission_pow_bounds) (theorem; a main declaration), declared in [LeanPool/C19Tunneling/Decay.lean, line 58](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Tunneling/Decay.lean#L58): “The scalar current ratio lies between two positive constants times the same exponential in strip width for identical propagating exterior leads.”
- [`Tunneling.row_transmission_bound`](https://leanpool.github.io/lean-pool/LeanPool/C19Tunneling/VariableStrip.html#Tunneling.row_transmission_bound) (theorem; a main declaration), declared in [LeanPool/C19Tunneling/VariableStrip.lean, line 80](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Tunneling/VariableStrip.lean#L80): “An ordered scalar strip with uniformly evanescent real rows satisfies an exponential upper bound without a constant interior coefficient.”
- [`Tunneling.sharp_lead_obstruction`](https://leanpool.github.io/lean-pool/LeanPool/C19Tunneling/OutgoingLead.html#Tunneling.sharp_lead_obstruction) (theorem; a main declaration), declared in [LeanPool/C19Tunneling/OutgoingLead.lean, line 140](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Tunneling/OutgoingLead.lean#L140): “In the static axial harmonic sector, exact agreement on two consecutive planes with the constructed homogeneous populated outgoing lead forces the nonvanishing regulator to equal the lead everywhere.”

## Project

- Authors: G. D. Partin.
- Source: *LeanTunnelingDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanTunnelingDerivation](https://github.com/gpartin/LeanTunnelingDerivation), at commit [f4425ea2](https://github.com/gpartin/LeanTunnelingDerivation/tree/f4425ea289a7f7da5fcffb7d2e9f9586c9a7c826).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81U05, 39A21.
- In Lean Pool: [LeanPool/C19Tunneling](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Tunneling), from the card [LeanPool/projects/c19-tunneling.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-tunneling.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-tunneling.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-tunneling.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Tunneling](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Tunneling)
