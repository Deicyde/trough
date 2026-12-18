---
declaration: theorem
origin: cited
lean: LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell, LeanEinstein.Stage2.CorkscrewMaxwell.measured_fields, LeanEinstein.Wave.every_wavevector, LeanEinstein.Wave.directed_transport, LeanEinstein.Wave.energy_limit
statement: formalized
proof: formalized
---

# Polarized vacuum Maxwell waves and their energy and momentum on C19

> Constructs freely evolving vacuum plane waves for every nonzero spatial wave vector and admissible transverse semiaxes. At nonnegative macroscopic times the electric and magnetic readings converge along positive scales tending to zero when the rescaled integer sites and time layers approach the observation point. The limiting fields satisfy the four vacuum Maxwell equations and local energy and momentum conservation. The native energy limit accounts for both quadratures. The original axial launch satisfies exact staggered Maxwell laws.

*Quoted from the card [LeanPool/projects/c19-maxwell.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c19-maxwell.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell`](https://leanpool.github.io/lean-pool/LeanPool/C19Maxwell/Maxwell.html#LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell) (theorem; a main declaration), declared in [LeanPool/C19Maxwell/Maxwell.lean, line 60](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell/Maxwell.lean#L60): “Both handednesses of the axial vacuum launch satisfy the native update and the two divergence and staggered curl laws with a nonzero magnetic component.”
- [`LeanEinstein.Stage2.CorkscrewMaxwell.measured_fields`](https://leanpool.github.io/lean-pool/LeanPool/C19Maxwell/Maxwell.html#LeanEinstein.Stage2.CorkscrewMaxwell.measured_fields) (theorem; a main declaration), declared in [LeanPool/C19Maxwell/Maxwell.lean, line 219](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell/Maxwell.lean#L219): “Refining the native face differences along the dispersion branch at fixed macroscopic phase kz − √12 kt gives the electric and magnetic fields used in the continuum Maxwell solution.”
- [`LeanEinstein.Wave.every_wavevector`](https://leanpool.github.io/lean-pool/LeanPool/C19Maxwell/Radiation.html#LeanEinstein.Wave.every_wavevector) (theorem; a main declaration), declared in [LeanPool/C19Maxwell/Radiation.lean, line 107](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell/Radiation.lean#L107): “For every nonzero wave vector and semiaxes a and b with a > 0 and a² + b² ≤ 361, a freely evolving preparation yields a nonzero optical measurement. Sampling sequences exist for any position and nonnegative macroscopic time. Readings converge along any positive scales tending to zero whose rescaled integer sites and time layers tend to the observation point, yielding vacuum Maxwell fields with local energy and momentum conservation.”
- [`LeanEinstein.Wave.directed_transport`](https://leanpool.github.io/lean-pool/LeanPool/C19Maxwell/Radiation.html#LeanEinstein.Wave.directed_transport) (theorem; a main declaration), declared in [LeanPool/C19Maxwell/Radiation.lean, line 37](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell/Radiation.lean#L37): “For positive wave number the energy flux and momentum are nonnegative multiples of the propagation direction. Both point along it where energy density is positive and vanish at zero energy density. The projection of each stress-flux column onto the propagation direction is the energy density times the corresponding direction component.”
- [`LeanEinstein.Wave.energy_limit`](https://leanpool.github.io/lean-pool/LeanPool/C19Maxwell/NativeEnergy.html#LeanEinstein.Wave.energy_limit) (theorem; a main declaration), declared in [LeanPool/C19Maxwell/NativeEnergy.lean, line 128](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell/NativeEnergy.lean#L128): “The scaled forward kinetic and site potential energies together converge to the sum of the energy densities in two real quadrature readings.”

## Project

- Authors: G. D. Partin.
- Source: *LeanMaxwellDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanMaxwellDerivation](https://github.com/gpartin/LeanMaxwellDerivation), at commit [8ba1c40f](https://github.com/gpartin/LeanMaxwellDerivation/tree/8ba1c40fa36fa88d01a8c658680f2f33d920c64f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 78A25, 35L05.
- In Lean Pool: [LeanPool/C19Maxwell](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell), from the card [LeanPool/projects/c19-maxwell.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c19-maxwell.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/c19-maxwell.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c19-maxwell.yaml)
- [Lean Pool at 8288221d: LeanPool/C19Maxwell](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19Maxwell)
