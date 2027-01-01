---
declaration: theorem
origin: cited
lean: LeanNewton.action_phase_charge_first_moment_increment, LeanNewton.action_centered_center_acceleration_eq_outward_moment_variation, LeanNewton.radial_limit, LeanNewton.measured_slope, LeanNewton.far_release, LeanNewton.two_site_clock_sector_does_not_determine_action_moment, LeanNewton.two_site_phase_family_not_closed_one_step, LeanNewton.two_site_action_update_inward_current_witness, LeanNewton.center_acceleration_inverse_square_of_clock_response
statement: formalized
proof: formalized
---

# Native C19 clock response, center acceleration and material-current obstructions

> Finite antisymmetric bond currents yield exact first-moment and center-of-charge acceleration identities. On the exact populated point family, the calibrated clock gradient has an inverse-square limit and the observed material phase has a proportional linear response. Matched and mismatched temporal roots have distinct release admixtures. Explicit two-site native configurations show equal regulator density need not determine the signed current moment, and the fixed-amplitude phase family is not closed under one native update. The material acceleration limit is conditional on a separately supplied positive response coefficient. No universal inverse-square matter force or gravitational trajectory is asserted.

*Quoted from the card [LeanPool/projects/c19-newton.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-newton.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 9 main results, each with its informal statement quoted from the card. The scan finds 9 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanNewton.action_phase_charge_first_moment_increment`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/ActionCenterBridge.html#LeanNewton.action_phase_charge_first_moment_increment) (theorem; a main declaration), declared in [LeanPool/C19Newton/ActionCenterBridge.lean, line 33](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/ActionCenterBridge.lean#L33): “Two consecutive phase-charge layers along a native action update have an exact first-moment difference given by the outward flux.”
- [`LeanNewton.action_centered_center_acceleration_eq_outward_moment_variation`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/ActionCenterBridge.html#LeanNewton.action_centered_center_acceleration_eq_outward_moment_variation) (theorem; a main declaration), declared in [LeanPool/C19Newton/ActionCenterBridge.lean, line 83](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/ActionCenterBridge.lean#L83): “For nonzero time step and a nonzero common charge denominator, two action updates give the centered charge acceleration as minus the change of the outward flux moment divided by charge and time step.”
- [`LeanNewton.radial_limit`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/Gradient.html#LeanNewton.radial_limit) (theorem; a main declaration), declared in [LeanPool/C19Newton/Gradient.lean, line 62](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/Gradient.lean#L62): “For every positive continuum radius the signed short-baseline limit of the calibrated clock contrast is negative and proportional to the inverse square of the radius.”
- [`LeanNewton.measured_slope`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/Phase.html#LeanNewton.measured_slope) (theorem; a main declaration), declared in [LeanPool/C19Newton/Phase.lean, line 93](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/Phase.lean#L93): “Away from the source the measured two-layer material phase cosine on the same populated point history has a strength derivative proportional to the measured clock derivative.”
- [`LeanNewton.far_release`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/Release.html#LeanNewton.far_release) (theorem; a main declaration), declared in [LeanPool/C19Newton/Release.lean, line 119](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/Release.lean#L119): “For any preparation scale different from one, sufficiently distant sites and sufficiently small nonzero strength have admissible temporal roots, zero opposite-root admixture when matched, and nonzero admixture when mismatched.”
- [`LeanNewton.two_site_clock_sector_does_not_determine_action_moment`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/SourceResponseObstruction.html#LeanNewton.two_site_clock_sector_does_not_determine_action_moment) (theorem; a main declaration), declared in [LeanPool/C19Newton/SourceResponseObstruction.lean, line 34](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/SourceResponseObstruction.lean#L34): “Two explicitly constructed configurations on a two-site C19 neighbor geometry have the same regulator density everywhere, but one has zero directed native current moment and the other has a negative moment.”
- [`LeanNewton.two_site_phase_family_not_closed_one_step`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/BackgroundCriterion.html#LeanNewton.two_site_phase_family_not_closed_one_step) (theorem; a main declaration), declared in [LeanPool/C19Newton/BackgroundCriterion.lean, line 244](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/BackgroundCriterion.lean#L244): “The explicit phase family is not closed under the native centered update with the phase-twisted candidate as both initial layers.”
- [`LeanNewton.two_site_action_update_inward_current_witness`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/NativeResponseWitness.html#LeanNewton.two_site_action_update_inward_current_witness) (theorem; a main declaration), declared in [LeanPool/C19Newton/NativeResponseWitness.lean, line 33](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/NativeResponseWitness.lean#L33): “For the inverse-prepared previous layer, the native update returns the two-site phase-twisted candidate with negative directed current moment and nonzero native matter acceleration. This is a finite witness, not a gravitational trajectory.”
- [`LeanNewton.center_acceleration_inverse_square_of_clock_response`](https://leanpool.github.io/lean-pool/LeanPool/C19Newton/NewtonComparison.html#LeanNewton.center_acceleration_inverse_square_of_clock_response) (theorem; a main declaration), declared in [LeanPool/C19Newton/NewtonComparison.lean, line 63](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton/NewtonComparison.lean#L63): “For a positive preparation-independent response coefficient and a positive radius, an acceleration assumed to equal the clock response at every baseline has the negative inverse-square short-baseline limit. The response hypothesis is explicit.”

## Project

- Authors: G. D. Partin.
- Source: *LeanNewtonDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanNewtonDerivation](https://github.com/gpartin/LeanNewtonDerivation), at commit [fbc7ec21](https://github.com/gpartin/LeanNewtonDerivation/tree/fbc7ec2181f23927fac093c00ab30a5fb9061138).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 39A14, 81T25.
- In Lean Pool: [LeanPool/C19Newton](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton), from the card [LeanPool/projects/c19-newton.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-newton.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-newton.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-newton.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Newton](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Newton)
