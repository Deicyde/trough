---
declaration: theorem
origin: cited
lean: C19KdV.Packet.native_projected_steepening, C19KdV.Packet.native_slow_steepening_nonzero, C19KdV.Packet.axis_tangent_energy_coercive, C19KdV.native_cubic_time_matches_linearized_lax, C19KdV.native_slow_linearized_lax_witness
statement: formalized
proof: formalized
---

# Slow acoustic steepening and centered energy on an occupied C19 lattice

> The centered C19 update with live matter and regulator fields yields cubic phase dispersion on its slow occupied acoustic branch. The mixed derivative of the exact axis bond and time-link residual equals the stationary-current curvature. Normalizing that curvature gives a negative steepening coefficient on the slow interval. A coercive energy controls the forced frozen tangent. A linearized Lax comparison matches the native cubic phase after time rescaling. Nonlinear packet convergence remains open.

*Quoted from the card [LeanPool/projects/c19-korteweg-de-vries.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-korteweg-de-vries.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19KdV.Packet.native_projected_steepening`](https://leanpool.github.io/lean-pool/LeanPool/C19KortewegDeVries/PacketProjection.html#C19KdV.Packet.native_projected_steepening) (theorem; a main declaration), declared in [LeanPool/C19KortewegDeVries/PacketProjection.lean, line 172](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries/PacketProjection.lean#L172): “The moving-profile phase defect yields the stationary ray curvature.”
- [`C19KdV.Packet.native_slow_steepening_nonzero`](https://leanpool.github.io/lean-pool/LeanPool/C19KortewegDeVries/PacketProjection.html#C19KdV.Packet.native_slow_steepening_nonzero) (theorem; a main declaration), declared in [LeanPool/C19KortewegDeVries/PacketProjection.lean, line 178](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries/PacketProjection.lean#L178): “The mixed derivative of the projected phase defect is positive throughout the slow interval.”
- [`C19KdV.Packet.axis_tangent_energy_coercive`](https://leanpool.github.io/lean-pool/LeanPool/C19KortewegDeVries/PacketTangentEnergy.html#C19KdV.Packet.axis_tangent_energy_coercive) (theorem; a main declaration), declared in [LeanPool/C19KortewegDeVries/PacketTangentEnergy.lean, line 201](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries/PacketTangentEnergy.lean#L201): “The exact centered tangent energy controls the increment all along the axis band.”
- [`C19KdV.native_cubic_time_matches_linearized_lax`](https://leanpool.github.io/lean-pool/LeanPool/C19KortewegDeVries/TauCetiLinearizedLax.html#C19KdV.native_cubic_time_matches_linearized_lax) (theorem; a main declaration), declared in [LeanPool/C19KortewegDeVries/TauCetiLinearizedLax.lean, line 117](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries/TauCetiLinearizedLax.lean#L117): “The limiting reference harmonic time derivative equals the native rescaling of the independently linearized Lax commutator.”
- [`C19KdV.native_slow_linearized_lax_witness`](https://leanpool.github.io/lean-pool/LeanPool/C19KortewegDeVries/TauCetiLinearizedLax.html#C19KdV.native_slow_linearized_lax_witness) (theorem; a main declaration), declared in [LeanPool/C19KortewegDeVries/TauCetiLinearizedLax.lean, line 131](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries/TauCetiLinearizedLax.lean#L131): “An actual nonzero live slow branch has negative cubic coefficient and a nonzero independent Lax linearization at quadrature.”

## Project

- Authors: G. D. Partin.
- Source: *LeanKortewegDeVriesDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanKortewegDeVriesDerivation](https://github.com/gpartin/LeanKortewegDeVriesDerivation), at commit [5b42ea3a](https://github.com/gpartin/LeanKortewegDeVriesDerivation/tree/5b42ea3a9e1daedccbb44375c7a79a561541055f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 37M05, 39A30, 35Q55.
- In Lean Pool: [LeanPool/C19KortewegDeVries](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries), from the card [LeanPool/projects/c19-korteweg-de-vries.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-korteweg-de-vries.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-korteweg-de-vries.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-korteweg-de-vries.yaml)
- [Lean Pool at e17b2049: LeanPool/C19KortewegDeVries](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19KortewegDeVries)
