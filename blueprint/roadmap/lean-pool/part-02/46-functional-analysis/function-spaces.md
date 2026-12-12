---
declaration: theorem
origin: cited
lean: Rd.LocalMeansBump.besov_iff_atomic, Rd.memTriebelLizorkin_iff_atomic, Rd.memSobolev_bessel_iff_memTriebelLizorkinDistr, Daubechies.besov_iff_coeff_d4, Haar.memEMethod_stepCouple_iff_modulus, ApproximationScheme.memKMethod_reiteration
statement: formalized
proof: formalized
---

# Characterizations of Besov, Triebel–Lizorkin and Sobolev spaces

> Formalizes characterizations of function spaces by finite differences, local means, atoms, wavelet coefficients and best approximation. The development includes approximation schemes, real interpolation, and extensions and traces on domains, as well as concrete results on Euclidean space and the torus.

*Quoted from the card [LeanPool/projects/function-spaces.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/function-spaces.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Rd.LocalMeansBump.besov_iff_atomic`](https://leanpool.github.io/lean-pool/LeanPool/FunctionSpaces/Rd/Atoms/AtomAnalysis.html#Rd.LocalMeansBump.besov_iff_atomic) (theorem; a main declaration), declared in [LeanPool/FunctionSpaces/Rd/Atoms/AtomAnalysis.lean, line 583](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces/Rd/Atoms/AtomAnalysis.lean#L583): “Given a local-means bump, for finite p at least one, q at least one, and smoothness between zero and the integer atom order, finite Besov difference norm is equivalent to a regular-atom expansion with bounded overlap and finite coefficient norm.”
- [`Rd.memTriebelLizorkin_iff_atomic`](https://leanpool.github.io/lean-pool/LeanPool/FunctionSpaces/Rd/TriebelLizorkin/TriebelLizorkinAtoms.html#Rd.memTriebelLizorkin_iff_atomic) (theorem; a main declaration), declared in [LeanPool/FunctionSpaces/Rd/TriebelLizorkin/TriebelLizorkinAtoms.lean, line 770](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces/Rd/TriebelLizorkin/TriebelLizorkinAtoms.lean#L770): “For 1 < p < infinity, q > 1, and positive smoothness below the atom order, Triebel–Lizorkin membership is equivalent to an expansion by smooth dyadic atoms with finite coefficient norm.”
- [`Rd.memSobolev_bessel_iff_memTriebelLizorkinDistr`](https://leanpool.github.io/lean-pool/LeanPool/FunctionSpaces/Rd/BesselPotentials/BesselPotentialDistributions.html#Rd.memSobolev_bessel_iff_memTriebelLizorkinDistr) (theorem; a main declaration), declared in [LeanPool/FunctionSpaces/Rd/BesselPotentials/BesselPotentialDistributions.lean, line 173](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces/Rd/BesselPotentials/BesselPotentialDistributions.lean#L173): “In positive dimension and for 1 < p < infinity, Mathlib's Bessel potential space agrees with the distributional Triebel–Lizorkin space with second index two for every real smoothness.”
- [`Daubechies.besov_iff_coeff_d4`](https://leanpool.github.io/lean-pool/LeanPool/FunctionSpaces/Wavelets/Examples/Daubechies/D4Besov.html#Daubechies.besov_iff_coeff_d4) (theorem; a main declaration), declared in [LeanPool/FunctionSpaces/Wavelets/Examples/Daubechies/D4Besov.lean, line 186](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces/Wavelets/Examples/Daubechies/D4Besov.lean#L186): “For complex-valued Lp functions on the real line with 1 ≤ p < infinity, q ≥ 1 and 0 < s < 2 − log₂(1 + √3), the Besov difference norm is finite exactly when the combined norm of the D4 scaling and wavelet coefficients is finite.”
- [`Haar.memEMethod_stepCouple_iff_modulus`](https://leanpool.github.io/lean-pool/LeanPool/FunctionSpaces/Wavelets/Examples/DyadicStepsQuasiBanach.html#Haar.memEMethod_stepCouple_iff_modulus) (theorem; a main declaration), declared in [LeanPool/FunctionSpaces/Wavelets/Examples/DyadicStepsQuasiBanach.lean, line 583](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces/Wavelets/Examples/DyadicStepsQuasiBanach.lean#L583): “For 0 < p ≤ 1, positive q and 0 < s < 1/p, approximation by dyadic steps in Lp on the unit interval characterizes the space given by the first-order modulus of smoothness.”
- [`ApproximationScheme.memKMethod_reiteration`](https://leanpool.github.io/lean-pool/LeanPool/FunctionSpaces/ApproximationSpaces/Interpolation/Reiteration.html#ApproximationScheme.memKMethod_reiteration) (theorem; a main declaration), declared in [LeanPool/FunctionSpaces/ApproximationSpaces/Interpolation/Reiteration.lean, line 770](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces/ApproximationSpaces/Interpolation/Reiteration.lean#L770): “The continuous real K-method satisfies the reiteration formula for a bounded linear map at two distinct interior interpolation parameters, an interior outer parameter, and exponents at least one.”

## Project

- Authors: Mario Ullrich.
- Source: [https://github.com/mario-ullrich/Lean-FunctionSpaces/blob/d8b2b349567adb7ad049d517dec50bff4165e606/README.md](https://github.com/mario-ullrich/Lean-FunctionSpaces/blob/d8b2b349567adb7ad049d517dec50bff4165e606/README.md).
- Project repository: [mario-ullrich/Lean-FunctionSpaces](https://github.com/mario-ullrich/Lean-FunctionSpaces), at commit [d8b2b349](https://github.com/mario-ullrich/Lean-FunctionSpaces/tree/d8b2b349567adb7ad049d517dec50bff4165e606).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 46E35, 46B70, 42C40.
- In Lean Pool: [LeanPool/FunctionSpaces](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces), from the card [LeanPool/projects/function-spaces.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/function-spaces.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/function-spaces.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/function-spaces.yaml)
- [Lean Pool at 96955412: LeanPool/FunctionSpaces](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FunctionSpaces)
