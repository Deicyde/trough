---
declaration: theorem
origin: cited
lean: KleinGordonFormal.v405_yields_klein_gordon_and_schrodinger, KleinGordonFormal.smooth_standard_KG_native_evolution_bound, KleinGordonFormal.smooth_standard_KG_family_converges
statement: formalized
proof: formalized
---

# General smooth-reference convergence for a C19 Klein-Gordon lattice

> Derives a scalar tangent and finite-mode Klein-Gordon and Schrodinger readouts from a reciprocal two-field C19 lattice action. For standard Klein-Gordon references satisfying the C19 weighted Hessian identity, the exact scalar evolution has a uniform finite-horizon phase error estimate. It requires positive time steps at most one and smooth time and bond restrictions with uniform fourth-derivative bounds. With a common time-derivative bound, the position and staggered-velocity errors tend to zero sitewise as the time step, uniform initial phase error bound, and fourth bond-derivative bound vanish.

*Quoted from the card [LeanPool/projects/klein-gordon-derivation.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/klein-gordon-derivation.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`KleinGordonFormal.v405_yields_klein_gordon_and_schrodinger`](https://leanpool.github.io/lean-pool/LeanPool/KleinGordonDerivation/Core/KleinGordon010Certificate.html#KleinGordonFormal.v405_yields_klein_gordon_and_schrodinger) (theorem; a main declaration), declared in [LeanPool/KleinGordonDerivation/Core/KleinGordon010Certificate.lean, line 71](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KleinGordonDerivation/Core/KleinGordon010Certificate.lean#L71): “Packages the action-derived selected scalar tangent, normalized long-wave Klein-Gordon spectral readout, and positive-frequency low-momentum Schrodinger finite-mode readout.”
- [`KleinGordonFormal.smooth_standard_KG_native_evolution_bound`](https://leanpool.github.io/lean-pool/LeanPool/KleinGordonDerivation/Core/KleinGordon014EvolutionConvergence.html#KleinGordonFormal.smooth_standard_KG_native_evolution_bound) (theorem; a main declaration), declared in [LeanPool/KleinGordonDerivation/Core/KleinGordon014EvolutionConvergence.lean, line 152](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KleinGordonDerivation/Core/KleinGordon014EvolutionConvergence.lean#L152): “For positive time steps at most one, bounds the uniform phase error between the exact scalar evolution and sampled references satisfying the standard Klein-Gordon equation at lattice sites and the C19 weighted Hessian identity. The time and positive-bond restrictions are C4 and have uniform fourth-derivative bounds Mt and Ms. On a horizon T with uniform initial phase error at most E0, the error is bounded by exp(458 T) [E0 + T (Mt dt^2 / 12 + 2 Ms)].”
- [`KleinGordonFormal.smooth_standard_KG_family_converges`](https://leanpool.github.io/lean-pool/LeanPool/KleinGordonDerivation/Core/KleinGordon014EvolutionConvergence.html#KleinGordonFormal.smooth_standard_KG_family_converges) (theorem; a main declaration), declared in [LeanPool/KleinGordonDerivation/Core/KleinGordon014EvolutionConvergence.lean, line 196](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KleinGordonDerivation/Core/KleinGordon014EvolutionConvergence.lean#L196): “For standard Klein-Gordon references satisfying the C19 weighted Hessian identity and C4 time and positive-bond restrictions, the fourth time-derivative bound is common to the family. On a fixed finite horizon, the position and staggered-velocity errors vanish at every site as the time step, the uniform initial phase error bound, and the fourth bond-derivative bound all tend to zero.”

## Project

- Authors: G. D. Partin.
- Source: *Lean Klein-Gordon and Schrodinger Derivation* by G. D. Partin.
- Project repository: [gpartin/LeanKleinGordonDerivation](https://github.com/gpartin/LeanKleinGordonDerivation), at commit [267aa174](https://github.com/gpartin/LeanKleinGordonDerivation/tree/267aa174933cae6ddf1f7807a5198a5a318d8572).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 35L05, 35Q40, 65M12, 81T25.
- In Lean Pool: [LeanPool/KleinGordonDerivation](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KleinGordonDerivation), from the card [LeanPool/projects/klein-gordon-derivation.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/klein-gordon-derivation.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/klein-gordon-derivation.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/klein-gordon-derivation.yaml)
- [Lean Pool at 96955412: LeanPool/KleinGordonDerivation](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KleinGordonDerivation)
