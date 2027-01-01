---
declaration: theorem
origin: cited
lean: StressEnergy.energyMoment_hasDerivAt, StressEnergy.centered_energy_moment_balance, StressEnergy.directedEnergyFlux_projection, StressEnergy.parallel_flux_unique, StressEnergy.c19_pair_finite_domain, StressEnergy.c19_energy_finite_domain, StressEnergy.c19_cone_has_bounded_path
statement: formalized
proof: formalized
---

# Native C19 energy transport and finite causal cones

> From the unchanged two-field C19 action, regional interface power yields a spatial energy-moment current. For a nonzero time step, the centered native update obeys the same balance with its nonlinear work defect. Specializing the finite dot-product identity to C19 face and edge offsets gives the parallel vector representation of directed bond power. Agreement of both initial layers on the n-hop C19 stencil halo suffices for field agreement after n updates. Regional energy agreement uses one additional halo. Stencil reachability has path certificates with axis and Manhattan hop bounds. Physical momentum stress and a continuum tensor limit remain open.

*Quoted from the card [LeanPool/projects/c19-stress-energy.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-stress-energy.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`StressEnergy.energyMoment_hasDerivAt`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/EnergyMoment.html#StressEnergy.energyMoment_hasDerivAt) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/EnergyMoment.lean, line 143](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/EnergyMoment.lean#L143): “The first spatial moment of regional energy has derivative equal to the action-derived interface current.”
- [`StressEnergy.centered_energy_moment_balance`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/CenteredBalance.html#StressEnergy.centered_energy_moment_balance) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/CenteredBalance.lean, line 34](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/CenteredBalance.lean#L34): “For a nonzero time step, the centered native update has the same energy-moment balance with its exact nonlinear work defect.”
- [`StressEnergy.directedEnergyFlux_projection`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/SpatialFlux.html#StressEnergy.directedEnergyFlux_projection) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/SpatialFlux.lean, line 62](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/SpatialFlux.lean#L62): “The face- and edge-normalized C19 vector flux projects to the action-derived directed bond power.”
- [`StressEnergy.parallel_flux_unique`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/SpatialFlux.html#StressEnergy.parallel_flux_unique) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/SpatialFlux.lean, line 86](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/SpatialFlux.lean#L86): “The C19 bond-power projection uniquely fixes the coefficient of a vector flux parallel to that bond.”
- [`StressEnergy.c19_pair_finite_domain`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/C19Cone.html#StressEnergy.c19_pair_finite_domain) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/C19Cone.lean, line 83](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/C19Cone.lean#L83): “Agreement of both initial layers on the n-hop C19 stencil halo suffices for both native fields to agree on the target region after n synchronous updates.”
- [`StressEnergy.c19_energy_finite_domain`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/C19Cone.html#StressEnergy.c19_energy_finite_domain) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/C19Cone.lean, line 97](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/C19Cone.lean#L97): “Agreement of both initial layers on the C19 update halo with one extra energy halo suffices for regional energy agreement.”
- [`StressEnergy.c19_cone_has_bounded_path`](https://leanpool.github.io/lean-pool/LeanPool/C19StressEnergy/C19Path.html#StressEnergy.c19_cone_has_bounded_path) (theorem; a main declaration), declared in [LeanPool/C19StressEnergy/C19Path.lean, line 156](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy/C19Path.lean#L156): “Every site in the iterated C19 stencil halo has a path certificate with explicit axis and Manhattan displacement bounds.”

## Project

- Authors: G. D. Partin.
- Source: *LeanStressEnergyDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanStressEnergyDerivation](https://github.com/gpartin/LeanStressEnergyDerivation), at commit [fafdcd9b](https://github.com/gpartin/LeanStressEnergyDerivation/tree/fafdcd9bffcc3a0e0457168619d78bc5fb8c193c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 37K05, 70H15.
- In Lean Pool: [LeanPool/C19StressEnergy](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy), from the card [LeanPool/projects/c19-stress-energy.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-stress-energy.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-stress-energy.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-stress-energy.yaml)
- [Lean Pool at e17b2049: LeanPool/C19StressEnergy](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19StressEnergy)
