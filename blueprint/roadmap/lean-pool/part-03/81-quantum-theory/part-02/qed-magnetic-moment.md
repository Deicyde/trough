---
declaration: theorem
origin: cited
lean: QED.WickModel.lszAmplitude_pauli_landeFactor_limit, QED.TwoLoop.isFormFactorPair_vertexOrderFive_pauli_limit, QED.TwoLoop.jointEnergyFirstIntegrable_vertexOrderFive, QED.Lepton.isFormFactorPair_vertexOrderFive_lepton_pauli_limit, QED.Graded.isSpinFormFactorPair_lszFive_lepton_pauli_limit
statement: formalized
proof: formalized
---

# One- and two-loop electron magnetic moment in perturbative QED

> Formalizes the one- and two-loop Pauli form-factor limits for the electron in an on-shell perturbative QED model using Pauli–Villars regulators. The development derives the Schwinger and Petermann–Sommerfield coefficients and proves the heavier-lepton corrections and certified bounds for muon and tau mass-ratio intervals.

*Quoted from the card [LeanPool/projects/qed-magnetic-moment.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/qed-magnetic-moment.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`QED.WickModel.lszAmplitude_pauli_landeFactor_limit`](https://leanpool.github.io/lean-pool/LeanPool/QEDMagneticMoment/Frozen/WickModel/LszAmplitudePauliLandeFactorLimit.html#QED.WickModel.lszAmplitude_pauli_landeFactor_limit) (theorem; a main declaration), declared in [LeanPool/QEDMagneticMoment/Frozen/WickModel/LszAmplitudePauliLandeFactorLimit.lean, line 50](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment/Frozen/WickModel/LszAmplitudePauliLandeFactorLimit.lean#L50): “With positive electron mass, nonzero charge, Pauli–Villars regulators, and a smooth compactly supported profile nonzero somewhere on the nonnegative axis, the one-loop on-shell Wick model gives the Pauli limit α/(2π) and the response and wave-packet Landé limits 2(1 + α/(2π)), where α = e²/(4π).”
- [`QED.TwoLoop.isFormFactorPair_vertexOrderFive_pauli_limit`](https://leanpool.github.io/lean-pool/LeanPool/QEDMagneticMoment/Frozen/TwoLoop/VertexOrderFivePauliLimit.html#QED.TwoLoop.isFormFactorPair_vertexOrderFive_pauli_limit) (theorem; a main declaration), declared in [LeanPool/QEDMagneticMoment/Frozen/TwoLoop/VertexOrderFivePauliLimit.lean, line 64](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment/Frozen/TwoLoop/VertexOrderFivePauliLimit.lean#L64): “For positive electron mass and nonzero charge, in the Pauli–Villars model at positive-energy on-shell momenta, the normalized Pauli component 16π⁴F₂/e⁴ of the order-e⁵ one-particle-irreducible vertex tends to 197/144 + π²/12 − (π²/2) log 2 + (3/4) ζ(3). The vertex is formed by taking ε to zero from above at fixed momenta, regulators and counterterms. Next the positive spacelike momentum-transfer square tends to zero at fixed regulators and counterterms. The photon regulators are then removed jointly, followed by the limit of infinite regulator-fermion masses.”
- [`QED.TwoLoop.jointEnergyFirstIntegrable_vertexOrderFive`](https://leanpool.github.io/lean-pool/LeanPool/QEDMagneticMoment/Frozen/TwoLoop/JointEnergyFirstIntegrableVertexOrderFive.html#QED.TwoLoop.jointEnergyFirstIntegrable_vertexOrderFive) (theorem; a main declaration), declared in [LeanPool/QEDMagneticMoment/Frozen/TwoLoop/JointEnergyFirstIntegrableVertexOrderFive.lean, line 30](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment/Frozen/TwoLoop/JointEnergyFirstIntegrableVertexOrderFive.lean#L30): “With positive ε and the Pauli–Villars cancellation identities, every contraction contributing to the order-e⁵ one-particle-irreducible vertex is jointly energy-first integrable at momentum-conserving external momenta.”
- [`QED.Lepton.isFormFactorPair_vertexOrderFive_lepton_pauli_limit`](https://leanpool.github.io/lean-pool/LeanPool/QEDMagneticMoment/Frozen/Lepton/VertexOrderFiveLeptonPauliLimit.html#QED.Lepton.isFormFactorPair_vertexOrderFive_lepton_pauli_limit) (theorem; a main declaration), declared in [LeanPool/QEDMagneticMoment/Frozen/Lepton/VertexOrderFiveLeptonPauliLimit.lean, line 60](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment/Frozen/Lepton/VertexOrderFiveLeptonPauliLimit.lean#L60): “For finitely many heavier charged lepton flavours, with Pauli–Villars conditions for every flavour, the normalized Pauli limit 16π⁴F₂/e⁴ adds a sum of mass-dependent vacuum-polarization contributions to the electron-only coefficient. The same order of vertex and regulator limits applies at positive-energy on-shell momenta.”
- [`QED.Graded.isSpinFormFactorPair_lszFive_lepton_pauli_limit`](https://leanpool.github.io/lean-pool/LeanPool/QEDMagneticMoment/Frozen/Graded/LszFiveLeptonPauliLimit.html#QED.Graded.isSpinFormFactorPair_lszFive_lepton_pauli_limit) (theorem; a main declaration), declared in [LeanPool/QEDMagneticMoment/Frozen/Graded/LszFiveLeptonPauliLimit.lean, line 43](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment/Frozen/Graded/LszFiveLeptonPauliLimit.lean#L43): “For positive electron mass, nonzero charge and finitely many heavier lepton flavours, under the per-flavour Pauli–Villars conditions, the graded on-shell model has renormalized counterterms and an order-e⁵ LSZ amplitude at sufficiently small positive spacelike transfer between positive-energy on-shell momenta. Its normalized Pauli component 16π⁴F₂/e⁴ tends to the two-loop coefficient including the heavy-lepton contributions.”

## Project

- Authors: Scott Armstrong.
- Source: [https://github.com/scottnarmstrong/QED-dev/blob/9a2ed7bcba779a9e8e3167b6f3a1da47db9c31e7/docs/campaign/DECISIONS.md](https://github.com/scottnarmstrong/QED-dev/blob/9a2ed7bcba779a9e8e3167b6f3a1da47db9c31e7/docs/campaign/DECISIONS.md).
- Mathematical source, as the card gives it: “Schwinger, Physical Review 73 (1948), 416. Petermann, Helvetica Physica Acta 30 (1957), 407. Sommerfield, Annals of Physics 5 (1958), 26–57. Passera, Physical Review D 75 (2007), 013002.”
- Project repository: [scottnarmstrong/QED-dev](https://github.com/scottnarmstrong/QED-dev), at commit [9a2ed7bc](https://github.com/scottnarmstrong/QED-dev/tree/9a2ed7bcba779a9e8e3167b6f3a1da47db9c31e7).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Scott Armstrong specified the models and theorem statements, directed AI proof development, and reviewed the frozen statements.”
- License: Apache-2.0.
- MSC2020: 81V10, 81T18, 81T15.
- In Lean Pool: [LeanPool/QEDMagneticMoment](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment), from the card [LeanPool/projects/qed-magnetic-moment.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/qed-magnetic-moment.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/qed-magnetic-moment.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/qed-magnetic-moment.yaml)
- [Lean Pool at e17b2049: LeanPool/QEDMagneticMoment](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QEDMagneticMoment)
