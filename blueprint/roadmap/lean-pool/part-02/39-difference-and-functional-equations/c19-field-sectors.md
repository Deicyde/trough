---
declaration: theorem
origin: cited
lean: LeanEinstein.Stage2.clock_from_measured_energy, LeanEinstein.Stage2.massive_ball_clock, LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell, LeanEinstein.Stage2.CorkscrewMaxwell.measured_fields, LeanEinstein.Stage2.three_sectors
statement: formalized
proof: formalized
---

# Clock Green function and free waves of a reciprocal cubic lattice action

> Establishes a first-order inverse-distance law for a declared magnitude clock on a rotating populated family, including refinement at fixed physical points inside a solid ball and a separate far-field limit. On vacuum it identifies transverse face differences of an exact circular wave satisfying the source-free Maxwell equations at fixed macroscopic phase. Full-action equality connects the model to the existing free linearized Dirac derivation. The three results use different preparations.

*Quoted from the card [LeanPool/projects/c19-field-sectors.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/c19-field-sectors.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanEinstein.Stage2.clock_from_measured_energy`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/SourceAudit.html#LeanEinstein.Stage2.clock_from_measured_energy) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/SourceAudit.lean, line 131](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors/Stage2/SourceAudit.lean#L131): “A decaying tangent on the admitted rotating family has its magnitude-clock perturbation uniquely determined by compactly supported measured energy.”
- [`LeanEinstein.Stage2.massive_ball_clock`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/ThreeSectors.html#LeanEinstein.Stage2.massive_ball_clock) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/ThreeSectors.lean, line 38](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors/Stage2/ThreeSectors.lean#L38): “The native clock deficit of a positive-radius solid ball converges on refinement and its far-field coefficient is proportional to the measured first-order mass.”
- [`LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.html#LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.lean, line 64](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.lean#L64): “Both handednesses of the axial vacuum launch satisfy the native update and the two divergence and staggered curl laws with a nonzero magnetic component.”
- [`LeanEinstein.Stage2.CorkscrewMaxwell.measured_fields`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.html#LeanEinstein.Stage2.CorkscrewMaxwell.measured_fields) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.lean, line 223](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.lean#L223): “Refining the native face differences along the dispersion branch at fixed macroscopic phase kz − √12 kt gives the electric and magnetic fields used in the continuum Maxwell solution.”
- [`LeanEinstein.Stage2.three_sectors`](https://leanpool.github.io/lean-pool/LeanPool/C19FieldSectors/Stage2/ThreeSectors.html#LeanEinstein.Stage2.three_sectors) (theorem; a main declaration), declared in [LeanPool/C19FieldSectors/Stage2/ThreeSectors.lean, line 59](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors/Stage2/ThreeSectors.lean#L59): “Combines the sphere clock tail, Maxwell solution and transverse free Dirac result, including the common continuum speed in native units.”

## Project

- Authors: G. D. Partin.
- Source: *Lean Einstein Derivation, Stage 2* by G. D. Partin.
- Project repository: [gpartin/LeanEinsteinDerivation](https://github.com/gpartin/LeanEinsteinDerivation), at commit [e30a7ca6](https://github.com/gpartin/LeanEinsteinDerivation/tree/e30a7ca6ec72e5f1f3bb55879993af4def112fe8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 39A12, 35J08, 78A25.
- In Lean Pool: [LeanPool/C19FieldSectors](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors), from the card [LeanPool/projects/c19-field-sectors.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/c19-field-sectors.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/c19-field-sectors.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/c19-field-sectors.yaml)
- [Lean Pool at 96955412: LeanPool/C19FieldSectors](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C19FieldSectors)
