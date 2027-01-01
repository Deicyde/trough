---
declaration: theorem
origin: cited
lean: LeanEinstein.Stage2.clock_from_measured_energy, LeanEinstein.Stage2.massive_ball_clock, LeanEinstein.Stage2.measuredWeakSourceResponse, LeanEinstein.Stage2.NewtonShell.newton_shell
statement: formalized
proof: formalized
---

# Clock Green function and inverse-distance response on C19

> Establishes a first-order inverse-distance law for a declared magnitude clock on a rotating populated family, including refinement at fixed physical points inside a solid ball and a separate far-field limit. This is a first-order clock response. Two-body motion is outside its scope. For one prepared spherical shell, clock differences vanish throughout the cavity in the limit and exterior clock readings agree with an equal-measured-energy point source. The original joint theorem remains available for the three different preparations.

*Quoted from the card [LeanPool/projects/c19-field-sectors.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-field-sectors.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanEinstein.Stage2.clock_from_measured_energy`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/SourceAudit.html#LeanEinstein.Stage2.clock_from_measured_energy) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/SourceAudit.lean, line 131](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19FieldSectors/Stage2/SourceAudit.lean#L131): “A decaying tangent on the admitted rotating family has its magnitude-clock perturbation uniquely determined by compactly supported measured energy.”
- [`LeanEinstein.Stage2.massive_ball_clock`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/SolidBallClock.html#LeanEinstein.Stage2.massive_ball_clock) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/SolidBallClock.lean, line 36](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19FieldSectors/Stage2/SolidBallClock.lean#L36): “The native clock deficit of a positive-radius solid ball converges on refinement and its far-field coefficient is proportional to the measured first-order mass.”
- [`LeanEinstein.Stage2.measuredWeakSourceResponse`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/MeasuredBalance.html#LeanEinstein.Stage2.measuredWeakSourceResponse) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/MeasuredBalance.lean, line 43](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19FieldSectors/Stage2/MeasuredBalance.lean#L43): “Provides an interface to measured_point_response at each layer. It packages the first-order energy and clock derivatives and the far-field inverse-distance limit for the fixed background coefficient 12 D / χref.”
- [`LeanEinstein.Stage2.NewtonShell.newton_shell`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/NewtonShell/Theorem.html#LeanEinstein.Stage2.NewtonShell.newton_shell) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/NewtonShell/Theorem.lean, line 140](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19FieldSectors/NewtonShell/Theorem.lean#L140): “For a prepared positive uniform shell on the V3.7 weak-source family, all interior differential clock readings tend to zero under refinement. At every exterior detector the limiting clock matches the separately evolved equal-energy point source.”

## Project

- Authors: G. D. Partin.
- Source: *LeanGravityDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanGravityDerivation](https://github.com/gpartin/LeanGravityDerivation), at commit [52589ede](https://github.com/gpartin/LeanGravityDerivation/tree/52589ede1eba48c1dfff09ede11b4b1c09073dc7).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 39A12, 35J08.
- In Lean Pool: [LeanPool/C19FieldSectors](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19FieldSectors), from the card [LeanPool/projects/c19-field-sectors.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-field-sectors.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-field-sectors.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-field-sectors.yaml)
- [Lean Pool at e17b2049: LeanPool/C19FieldSectors](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19FieldSectors)
