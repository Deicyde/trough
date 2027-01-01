---
declaration: theorem
origin: cited
lean: EhrenfestChallenge.lattice_motion, EhrenfestChallenge.lattice_momentum_conserved, EhrenfestChallenge.continuum_displacement_bound
statement: formalized
proof: formalized
---

# Free-packet Ehrenfest dynamics on the C19 lattice

> For continuous transverse packet spectra on the infinite C19 lattice, the native centered update gives exact affine centroid motion and conserved bond momentum under strict full-torus step stability. The position law requires a continuous derivative along the selected coordinate. An explicit band-and-step error bound quantifies the long-wave Ehrenfest limit.

*Quoted from the card [LeanPool/projects/c19-ehrenfest.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-ehrenfest.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`EhrenfestChallenge.lattice_motion`](https://leanpool.github.io/lean-pool/LeanPool/C19Ehrenfest/Statements.html#EhrenfestChallenge.lattice_motion) (theorem; a main declaration), declared in [LeanPool/C19Ehrenfest/Statements.lean, line 16](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Ehrenfest/Statements.lean#L16): “For a positive step whose squared size times the mode energy is strictly below four at every point of the torus, the position moment is affine in the time index, with rate derived from the centered characteristic root. The continuous packet spectrum has a continuous derivative along the selected coordinate.”
- [`EhrenfestChallenge.lattice_momentum_conserved`](https://leanpool.github.io/lean-pool/LeanPool/C19Ehrenfest/Statements.html#EhrenfestChallenge.lattice_momentum_conserved) (theorem; a main declaration), declared in [LeanPool/C19Ehrenfest/Statements.lean, line 24](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Ehrenfest/Statements.lean#L24): “For a continuous packet spectrum and a positive step with strict stability on the whole torus, the calibrated mean bond momentum is conserved.”
- [`EhrenfestChallenge.continuum_displacement_bound`](https://leanpool.github.io/lean-pool/LeanPool/C19Ehrenfest/Statements.html#EhrenfestChallenge.continuum_displacement_bound) (theorem; a main declaration), declared in [LeanPool/C19Ehrenfest/Statements.lean, line 30](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Ehrenfest/Statements.lean#L30): “For a positive step at most 1/25 and a nonnegative band radius, an explicit bound controls the difference between the native displacement and the free Schrödinger momentum prediction. The continuous spectrum has a continuous derivative along the selected coordinate, positive spectral weight, and coordinatewise band support.”

## Project

- Authors: G. D. Partin.
- Source: *LeanEhrenfestDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanEhrenfestDerivation](https://github.com/gpartin/LeanEhrenfestDerivation), at commit [8b64ef6d](https://github.com/gpartin/LeanEhrenfestDerivation/tree/8b64ef6d1ae76ebd04482969c3f6ae8ee760d26b).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81Q05, 39A14.
- In Lean Pool: [LeanPool/C19Ehrenfest](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Ehrenfest), from the card [LeanPool/projects/c19-ehrenfest.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-ehrenfest.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-ehrenfest.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-ehrenfest.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Ehrenfest](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Ehrenfest)
