---
declaration: theorem
origin: cited
lean: C19GrossPitaevskii.density_frequency_derivative, C19GrossPitaevskii.density_frequency_curvature, C19GrossPitaevskii.sound_matches, C19GrossPitaevskii.live_grid_eventually_above_cubic, C19GrossPitaevskii.two_gradient_recovers_native
statement: formalized
proof: formalized
---

# Density-dependent frequency and the scalar Gross–Pitaevskii obstruction

> The live centered C19 action determines the carrier frequency as a function of matter occupancy. The near-threshold limit preserves different phase and amplitude gradient coefficients. A scalar cubic equation fixed by the density and phase readouts matches the native sound term and falls strictly short of the native quartic term. The two-gradient linear response recovers both coefficients.

*Quoted from the card [LeanPool/projects/c19-gross-pitaevskii.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-gross-pitaevskii.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19GrossPitaevskii.density_frequency_derivative`](https://leanpool.github.io/lean-pool/LeanPool/C19GrossPitaevskii/FrequencyShift.html#C19GrossPitaevskii.density_frequency_derivative) (theorem; a main declaration), declared in [LeanPool/C19GrossPitaevskii/FrequencyShift.lean, line 49](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii/FrequencyShift.lean#L49): “The exact occupied carrier has a density derivative computed from its bare well balance and measured phase.”
- [`C19GrossPitaevskii.density_frequency_curvature`](https://leanpool.github.io/lean-pool/LeanPool/C19GrossPitaevskii/ThresholdCurvature.html#C19GrossPitaevskii.density_frequency_curvature) (theorem; a main declaration), declared in [LeanPool/C19GrossPitaevskii/ThresholdCurvature.lean, line 76](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii/ThresholdCurvature.lean#L76): “The density coupling, which is the local derivative of the carrier frequency, has a nonzero derivative at the restoring threshold.”
- [`C19GrossPitaevskii.sound_matches`](https://leanpool.github.io/lean-pool/LeanPool/C19GrossPitaevskii/Comparison.html#C19GrossPitaevskii.sound_matches) (theorem; a main declaration), declared in [LeanPool/C19GrossPitaevskii/Comparison.lean, line 42](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii/Comparison.lean#L42): “The density shift and phase gradient give exactly the native sound coefficient.”
- [`C19GrossPitaevskii.live_grid_eventually_above_cubic`](https://leanpool.github.io/lean-pool/LeanPool/C19GrossPitaevskii/Comparison.html#C19GrossPitaevskii.live_grid_eventually_above_cubic) (theorem; a main declaration), declared in [LeanPool/C19GrossPitaevskii/Comparison.lean, line 135](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii/Comparison.lean#L135): “For each fixed positive resolved axis wave number, sufficiently refined live lattice modes have squared frequencies exceeding the scalar cubic prediction.”
- [`C19GrossPitaevskii.two_gradient_recovers_native`](https://leanpool.github.io/lean-pool/LeanPool/C19GrossPitaevskii/Comparison.html#C19GrossPitaevskii.two_gradient_recovers_native) (theorem; a main declaration), declared in [LeanPool/C19GrossPitaevskii/Comparison.lean, line 149](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii/Comparison.lean#L149): “Keeping the distinct live amplitude and phase gradients yields the full limiting curve.”

## Project

- Authors: G. D. Partin.
- Source: *LeanGrossPitaevskiiDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanGrossPitaevskiiDerivation](https://github.com/gpartin/LeanGrossPitaevskiiDerivation), at commit [33524ff8](https://github.com/gpartin/LeanGrossPitaevskiiDerivation/tree/33524ff89b73a29a612d34523403aa634bd8b79f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 37M05, 39A30, 35Q55.
- In Lean Pool: [LeanPool/C19GrossPitaevskii](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii), from the card [LeanPool/projects/c19-gross-pitaevskii.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-gross-pitaevskii.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-gross-pitaevskii.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-gross-pitaevskii.yaml)
- [Lean Pool at e17b2049: LeanPool/C19GrossPitaevskii](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19GrossPitaevskii)
