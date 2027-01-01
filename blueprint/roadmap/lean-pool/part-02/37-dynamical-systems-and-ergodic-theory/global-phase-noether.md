---
declaration: theorem
origin: cited
lean: LeanNoether.substrate_potential_phase_contraction_zero, LeanNoether.substrate_lagrangian_phase_directional_derivative_zero, LeanNoether.canonical_momentum_is_kinetic_directional_derivative, LeanNoether.phaseLinkCharge_conserved
statement: formalized
proof: formalized
---

# Global phase symmetry of a finite lattice Lagrangian

> Proves the canonical kinetic momentum and the zero directional variation of a finite complex three-component lattice Lagrangian along its common global phase tangent. The symmetry proof includes the area and spring terms and both velocity fields. The discrete Euler–Lagrange equation in all state directions preserves the separate Ψ and weighted χ canonical phase charges on adjacent time links.

*Quoted from the card [LeanPool/projects/global-phase-noether.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/global-phase-noether.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanNoether.substrate_potential_phase_contraction_zero`](https://leanpool.github.io/lean-pool/LeanPool/GlobalPhaseNoether/PhaseContraction.html#LeanNoether.substrate_potential_phase_contraction_zero) (theorem; a main declaration), declared in [LeanPool/GlobalPhaseNoether/PhaseContraction.lean, line 169](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether/PhaseContraction.lean#L169): “The complete finite potential has zero real directional derivative along the common phase tangent, including local, directed-area, and spring contributions.”
- [`LeanNoether.substrate_lagrangian_phase_directional_derivative_zero`](https://leanpool.github.io/lean-pool/LeanPool/GlobalPhaseNoether/PhaseContraction.html#LeanNoether.substrate_lagrangian_phase_directional_derivative_zero) (theorem; a main declaration), declared in [LeanPool/GlobalPhaseNoether/PhaseContraction.lean, line 176](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether/PhaseContraction.lean#L176): “The full action has zero directional derivative along the common phase rotation when the kinetic and potential contributions are combined.”
- [`LeanNoether.canonical_momentum_is_kinetic_directional_derivative`](https://leanpool.github.io/lean-pool/LeanPool/GlobalPhaseNoether/CanonicalMomentum.html#LeanNoether.canonical_momentum_is_kinetic_directional_derivative) (theorem; a main declaration), declared in [LeanPool/GlobalPhaseNoether/CanonicalMomentum.lean, line 47](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether/CanonicalMomentum.lean#L47): “The canonical kinetic momentum is exactly the real directional derivative of the kinetic term in every finite coordinate direction. The proof applies the existing kinetic derivative from the shared C19 action to these coordinates.”
- [`LeanNoether.phaseLinkCharge_conserved`](https://leanpool.github.io/lean-pool/LeanPool/GlobalPhaseNoether/PhaseCharge.html#LeanNoether.phaseLinkCharge_conserved) (theorem; a main declaration), declared in [LeanPool/GlobalPhaseNoether/PhaseCharge.lean, line 171](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether/PhaseCharge.lean#L171): “At a nonzero time step, every centered solution of the full two-field Euler–Lagrange equation preserves both canonical phase charges from the incoming time link to the outgoing time link.”

## Project

- Authors: G. D. Partin.
- Source: *LeanNoetherDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanNoetherDerivation](https://github.com/gpartin/LeanNoetherDerivation), at commit [7bdd61ca](https://github.com/gpartin/LeanNoetherDerivation/tree/7bdd61caab20f0116fbd420717b50109fb574e58).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 37J35, 49J40, 70H03.
- In Lean Pool: [LeanPool/GlobalPhaseNoether](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether), from the card [LeanPool/projects/global-phase-noether.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/global-phase-noether.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/global-phase-noether.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/global-phase-noether.yaml)
- [Lean Pool at e17b2049: LeanPool/GlobalPhaseNoether](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GlobalPhaseNoether)
