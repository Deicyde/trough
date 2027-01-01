---
declaration: theorem
origin: cited
lean: RadiationPressure.recoil_experiment, RadiationPressure.Wide.first_interval_on_nine, RadiationPressure.Wide.next_interval_controls, RadiationPressure.Wide.followup_not_cleared_at_one_percent, StressEnergy.Momentum.native_ring_momentum_balance, RadiationPressure.Impulse.matched_impulse_over_window, RadiationPressure.Impulse.front_impulse_mismatch
statement: formalized
proof: formalized
---

# Live-slab recoil and axial momentum balance on a cubic lattice

> A prepared light pulse produces two signed phase-charge displacements on a live slab. The exact C19 planar update gives an axial momentum balance with interface stress and two translation remainders. Matched dark and optical-only controls split the budget into matter, transverse light, and longitudinal regulator contributions. In the first two updates across a five-plane window, the transverse loss exceeds the material gain. The whole-pulse balance after optical clearance remains open.

*Quoted from the card [LeanPool/projects/c19-radiation-recoil.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-radiation-recoil.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`RadiationPressure.recoil_experiment`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/Recoil.html#RadiationPressure.recoil_experiment) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/Recoil.lean, line 217](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/Recoil.lean#L217): “On the prepared planar slab, the incoming pulse gives a strictly positive normalized first charge-moment displacement. The mirrored pulse gives its negative, the matched no-pulse experiment gives zero, and the same-mask opposite phase advance gives a negative displacement. Over 99 percent of the conserved material phase charge remains on the original plane.”
- [`RadiationPressure.Wide.first_interval_on_nine`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/Followup.html#RadiationPressure.Wide.first_interval_on_nine) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/Followup.lean, line 228](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/Followup.lean#L228): “The first displacement on the nine-plane history equals the proved first recoil on the original planar preparation.”
- [`RadiationPressure.Wide.next_interval_controls`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/Followup.html#RadiationPressure.Wide.next_interval_controls) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/Followup.lean, line 276](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/Followup.lean#L276): “The same nine-plane history has a strictly forward displacement in the next interval. The mirrored preparation gives the negative displacement, and the matched no-pulse preparation gives zero.”
- [`RadiationPressure.Wide.followup_not_cleared_at_one_percent`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/ClearanceCheck.html#RadiationPressure.Wide.followup_not_cleared_at_one_percent) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/ClearanceCheck.lean, line 187](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/ClearanceCheck.lean#L187): “During the second forward interval, incoming transverse optical spring flow at the original slab plane exceeds one percent of the previous two intervals combined. The interval does not meet this clearance criterion.”
- [`StressEnergy.Momentum.native_ring_momentum_balance`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/MomentumWindow.html#StressEnergy.Momentum.native_ring_momentum_balance) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/MomentumWindow.lean, line 45](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/MomentumWindow.lean#L45): “Axial interface stresses cancel on a periodic planar quotient. The two native translation remainders determine the change of the total centered momentum.”
- [`RadiationPressure.Impulse.matched_impulse_over_window`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/SlabImpulse.html#RadiationPressure.Impulse.matched_impulse_over_window) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/SlabImpulse.lean, line 176](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/SlabImpulse.lean#L176): “The three matched momentum changes sum to the accumulated native translation remainder.”
- [`RadiationPressure.Impulse.front_impulse_mismatch`](https://leanpool.github.io/lean-pool/LeanPool/C19RadiationRecoil/ImpulseFront.html#RadiationPressure.Impulse.front_impulse_mismatch) (theorem; a main declaration), declared in [LeanPool/C19RadiationRecoil/ImpulseFront.lean, line 96](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil/ImpulseFront.lean#L96): “The transverse momentum loss exceeds the positive material momentum gain in the original early five-plane window, in common lattice units.”

## Project

- Authors: G. D. Partin.
- Source: *LeanRadiationPressureDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanRadiationPressureDerivation](https://github.com/gpartin/LeanRadiationPressureDerivation), at commit [82f7d0f0](https://github.com/gpartin/LeanRadiationPressureDerivation/tree/82f7d0f0da6f9a3c935c184cb531a795aafa9206).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 78A25, 81T25.
- In Lean Pool: [LeanPool/C19RadiationRecoil](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil), from the card [LeanPool/projects/c19-radiation-recoil.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-radiation-recoil.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-radiation-recoil.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-radiation-recoil.yaml)
- [Lean Pool at e17b2049: LeanPool/C19RadiationRecoil](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19RadiationRecoil)
