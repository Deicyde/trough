---
declaration: theorem
origin: cited
lean: DBN.H_zero_eq_riemannXi, DBN.riemannHypothesis_iff_onlyRealZeros_H_zero, DBN.isClosed_onlyRealZeros_H, DBN.deBruijn_of_isRealRootedLimit, DBN.riemannHypothesis_iff, DBN.newman_conjecture_infinite, DBN.onlyRealZeros_H_iff, DBN.deBruijnNewmanConstant_eq_zero
statement: formalized
proof: formalized
---

# The de Bruijn–Newman constant and the Riemann hypothesis

> Develops an entire family of cosine transforms with a rapidly decaying Jacobi theta kernel. Riemann's identity identifies the time-zero transform with the completed xi function under the change of variable s = (1 + iz)/2, with normalization 1/8. The Riemann hypothesis is equivalent to real-rootedness at time zero and to real-rootedness at every positive heat time. Dobner's argument gives infinitely many nonreal zeros at each negative time. Under the Riemann hypothesis the real-rooted heat times form the closed ray [0, ∞), and the de Bruijn–Newman constant is zero.

*Quoted from the card [LeanPool/projects/de-bruijn-newman.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/de-bruijn-newman.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`DBN.H_zero_eq_riemannXi`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/RiemannMellin.html#DBN.H_zero_eq_riemannXi) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/RiemannMellin.lean, line 232](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/RiemannMellin.lean#L232): “For every complex z, the time-zero theta-kernel cosine transform H₀(z) equals ξ((1 + iz)/2)/8.” Its source, as the card gives it: “Equation (1.2) of the accompanying note.”
- [`DBN.riemannHypothesis_iff_onlyRealZeros_H_zero`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/Zeros.html#DBN.riemannHypothesis_iff_onlyRealZeros_H_zero) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/Zeros.lean, line 107](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/Zeros.lean#L107): “Mathlib's Riemann hypothesis holds if and only if every zero of H₀ is real.” Its source, as the card gives it: “Section 3 of the accompanying note, using its equation (1.2).”
- [`DBN.isClosed_onlyRealZeros_H`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/Zeros.html#DBN.isClosed_onlyRealZeros_H) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/Zeros.lean, line 59](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/Zeros.lean#L59): “The set of real times t for which every zero of Hₜ is real is closed.” Its source, as the card gives it: “Extends the convergence argument in Section 3 of the accompanying note from a sequence of times tending to zero to any convergent sequence of real times.”
- [`DBN.deBruijn_of_isRealRootedLimit`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/DeBruijn.html#DBN.deBruijn_of_isRealRootedLimit) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/DeBruijn.lean, line 94](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/DeBruijn.lean#L94): “If H₀ is a locally uniform limit of real-rooted complex polynomials, Hₜ has only real zeros for each nonnegative real t.” Its source, as the card gives it: “The universal-factor step of Section 3 of the accompanying note, taking the earlier polynomial approximation step as a hypothesis.”
- [`DBN.riemannHypothesis_iff`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/PositiveTime.html#DBN.riemannHypothesis_iff) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/PositiveTime.lean, line 22](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/PositiveTime.lean#L22): “The Riemann hypothesis is equivalent to real-rootedness at every positive heat time.” Its source, as the card gives it: “Cavalcante, v1.2.0, Section 3.”
- [`DBN.newman_conjecture_infinite`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/PartB.html#DBN.newman_conjecture_infinite) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/PartB.lean, line 225](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/PartB.lean#L225): “At each negative heat time the transform has infinitely many nonreal zeros.” Its source, as the card gives it: “Dobner, arXiv:2005.05142v2, Section 3.1, case of the Riemann xi function. Cavalcante, v1.2.0, Section 4. Cavalcante's note credits Peter W. Murphy's independent prior Lean formalization, doi:10.5281/zenodo.23287832.”
- [`DBN.onlyRealZeros_H_iff`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/MainTheorem.html#DBN.onlyRealZeros_H_iff) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/MainTheorem.lean, line 33](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/MainTheorem.lean#L33): “Under the Riemann hypothesis, the real-rooted heat times are exactly the nonnegative real numbers.” Its source, as the card gives it: “Cavalcante, v1.2.0, main theorem, first display of the conclusion.”
- [`DBN.deBruijnNewmanConstant_eq_zero`](https://leanpool.github.io/lean-pool/LeanPool/DeBruijnNewman/MainTheorem.html#DBN.deBruijnNewmanConstant_eq_zero) (theorem; a main declaration), declared in [LeanPool/DeBruijnNewman/MainTheorem.lean, line 43](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman/MainTheorem.lean#L43): “Under the Riemann hypothesis, the infimum of real-rooted heat times is zero.” Its source, as the card gives it: “Cavalcante, v1.2.0, main theorem.”

## Project

- Authors: Sebastião de Abreu Cavalcante.
- Source: *The de Bruijn–Newman constant in Lean*, [doi:10.5281/zenodo.24961598](https://doi.org/10.5281/zenodo.24961598).
- Project repository: [sebastiaoabreu/debruijn-newman-lean](https://github.com/sebastiaoabreu/debruijn-newman-lean), at commit [e97ba3a5](https://github.com/sebastiaoabreu/debruijn-newman-lean/tree/e97ba3a55a0a388096bd89af946261007d76d5da).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11M26, 30D15.
- In Lean Pool: [LeanPool/DeBruijnNewman](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman), from the card [LeanPool/projects/de-bruijn-newman.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/de-bruijn-newman.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/de-bruijn-newman.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/de-bruijn-newman.yaml)
- [Lean Pool at 96955412: LeanPool/DeBruijnNewman](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DeBruijnNewman)
