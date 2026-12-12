---
declaration: theorem
origin: cited
lean: SandierSerfaty.triangularEnergy_le_wholeEnergy, SandierSerfaty.paperTriangularField_spec, SandierSerfaty.mul_triangularEnergy_le_torusEnergy, SandierSerfaty.div_two_pi_triangularEnergy_le_neutralEnergy, SandierSerfaty.sphereLogEnergy_asymptotics
statement: formalized
proof: formalized
---

# Triangular minimality for planar Coulomb renormalized energy

> Proves that the triangular lattice minimizes planar Coulomb renormalized energy at unit background density. Establishes the square-torus bound by periodic Voronoi comparison and a kernel-checked interval certificate, then derives the jellium bound and the linear term of optimal logarithmic energy on the two-sphere.

*Quoted from the card [LeanPool/projects/sandier-serfaty.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/sandier-serfaty.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SandierSerfaty.triangularEnergy_le_wholeEnergy`](https://leanpool.github.io/lean-pool/LeanPool/SandierSerfaty/Statements/Whole/Theorems/TriangularEnergyLeWholeEnergy.html#SandierSerfaty.triangularEnergy_le_wholeEnergy) (theorem; a main declaration), declared in [LeanPool/SandierSerfaty/Statements/Whole/Theorems/TriangularEnergyLeWholeEnergy.lean, line 55](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty/Statements/Whole/Theorems/TriangularEnergyLeWholeEnergy.lean#L55): “Every admissible field at unit background density has planar renormalized energy at least the triangular-lattice value, for every admissible cutoff family.”
- [`SandierSerfaty.paperTriangularField_spec`](https://leanpool.github.io/lean-pool/LeanPool/SandierSerfaty/Statements/Whole/Theorems/PaperTriangularFieldSpec.html#SandierSerfaty.paperTriangularField_spec) (theorem; a main declaration), declared in [LeanPool/SandierSerfaty/Statements/Whole/Theorems/PaperTriangularFieldSpec.lean, line 59](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty/Statements/Whole/Theorems/PaperTriangularFieldSpec.lean#L59): “The covolume-one triangular-lattice field is admissible and attains the triangular energy for every admissible cutoff family.”
- [`SandierSerfaty.mul_triangularEnergy_le_torusEnergy`](https://leanpool.github.io/lean-pool/LeanPool/SandierSerfaty/Statements/Torus/Theorems/MulTriangularEnergyLeTorusEnergy.html#SandierSerfaty.mul_triangularEnergy_le_torusEnergy) (theorem; a main declaration), declared in [LeanPool/SandierSerfaty/Statements/Torus/Theorems/MulTriangularEnergyLeTorusEnergy.lean, line 36](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty/Statements/Torus/Theorems/MulTriangularEnergyLeTorusEnergy.lean#L36): “The energy of n distinct points on the square torus of area n is at least n times the energy of one point on the covolume-one triangular torus, for n at least two.”
- [`SandierSerfaty.div_two_pi_triangularEnergy_le_neutralEnergy`](https://leanpool.github.io/lean-pool/LeanPool/SandierSerfaty/Statements/Jellium/Theorems/DivTwoPiTriangularEnergyLeNeutralEnergy.html#SandierSerfaty.div_two_pi_triangularEnergy_le_neutralEnergy) (theorem; a main declaration), declared in [LeanPool/SandierSerfaty/Statements/Jellium/Theorems/DivTwoPiTriangularEnergyLeNeutralEnergy.lean, line 48](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty/Statements/Jellium/Theorems/DivTwoPiTriangularEnergyLeNeutralEnergy.lean#L48): “The neutral planar jellium energy is at least the triangular Coulomb energy divided by 2π, in the normalization of Serfaty's lectures.” Its source, as the card gives it: “Derived from Theorem 1.2 of the Coulomb preprint. Serfaty's Lectures on Coulomb and Riesz Gases, Definition 11.4, supplies the normalization.”
- [`SandierSerfaty.sphereLogEnergy_asymptotics`](https://leanpool.github.io/lean-pool/LeanPool/SandierSerfaty/Statements/Sphere/Theorems/SphereLogEnergyAsymptotics.html#SandierSerfaty.sphereLogEnergy_asymptotics) (theorem; a main declaration), declared in [LeanPool/SandierSerfaty/Statements/Sphere/Theorems/SphereLogEnergyAsymptotics.lean, line 55](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty/Statements/Sphere/Theorems/SphereLogEnergyAsymptotics.lean#L55): “The minimum ordered-pair logarithmic energy of n points on the unit two-sphere equals (1/2 − log 2)n² − (n/2) log n plus n times the Brauchart–Hardin–Saff constant and o(n).”

## Project

- Authors: Scott Armstrong, Sylvia Serfaty.
- Source: *Triangular minimality for planar Coulomb renormalized energy*, [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf).
- Project repository: [scottnarmstrong/TriangularMinimality](https://github.com/scottnarmstrong/TriangularMinimality), at commit [cfb166a4](https://github.com/scottnarmstrong/TriangularMinimality/tree/cfb166a41ae363e0f6126ba360b6c499d4db78fa).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 82B05, 52C15, 31A05, 35Q56.
- In Lean Pool: [LeanPool/SandierSerfaty](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty), from the card [LeanPool/projects/sandier-serfaty.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/sandier-serfaty.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/sandier-serfaty.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/sandier-serfaty.yaml)
- [Lean Pool at 96955412: LeanPool/SandierSerfaty](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SandierSerfaty)
