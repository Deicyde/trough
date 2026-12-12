---
declaration: theorem
origin: cited
lean: AhlbergHoffman.exists_isShapeNorm_of_atom_lt_half, AhlbergHoffman.Strict.Shape.exists_isShapeNorm_of_iid, AhlbergHoffman.isShapeNorm_unique
statement: formalized
proof: formalized
---

# The limit shape in planar first-passage percolation

> Proves existence and uniqueness of the planar first-passage percolation shape norm for i.i.d. nonnegative edge weights under a subcritical zero atom and the finite second moment condition on the minimum of the four incident weights. Harris's lower bound yields the existence theorem for a law whose atom at its essential infimum has mass less than one half. The proof includes lattice passage times, sharpness estimates for Bernoulli bond percolation, and subadditive and uniform convergence arguments.

*Quoted from the card [LeanPool/projects/first-passage-percolation-shape.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/first-passage-percolation-shape.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`AhlbergHoffman.exists_isShapeNorm_of_atom_lt_half`](https://leanpool.github.io/lean-pool/LeanPool/FPPLimitShape/AhlbergHoffman/Statements/Main/ExistsIsShapeNormOfAtomLtHalf.html#AhlbergHoffman.exists_isShapeNorm_of_atom_lt_half) (theorem; a main declaration), declared in [LeanPool/FPPLimitShape/AhlbergHoffman/Statements/Main/ExistsIsShapeNormOfAtomLtHalf.lean, line 33](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FPPLimitShape/AhlbergHoffman/Statements/Main/ExistsIsShapeNormOfAtomLtHalf.lean#L33): “For independent, identically distributed nonnegative edge weights on the square lattice, assume that their common law assigns less than half its mass to its essential infimum and the minimum of the four weights incident to the origin has finite second moment. Then there is a deterministic norm on the plane such that, almost surely, the absolute difference between passage time from the origin and the norm at a lattice point, divided by its Euclidean distance from the origin, tends to zero uniformly as that distance tends to infinity.” Its source, as the card gives it: “Armstrong–Bou-Rabee, Part I, Sections 1–2, (1.2).”
- [`AhlbergHoffman.Strict.Shape.exists_isShapeNorm_of_iid`](https://leanpool.github.io/lean-pool/LeanPool/FPPLimitShape/AhlbergHoffman/Strict/Infra/Shape/Theorem.html#AhlbergHoffman.Strict.Shape.exists_isShapeNorm_of_iid) (theorem; a main declaration), declared in [LeanPool/FPPLimitShape/AhlbergHoffman/Strict/Infra/Shape/Theorem.lean, line 31](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FPPLimitShape/AhlbergHoffman/Strict/Infra/Shape/Theorem.lean#L31): “For independent, identically distributed nonnegative edge weights on the square lattice with a finite second moment for the minimum of the four weights incident to the origin, the same uniform shape limit holds if the common law's mass at zero is below the lattice's bond percolation critical probability.” Its source, as the card gives it: “Auffinger–Damron–Hanson, arXiv:1511.03262v2, Theorem 2.16, as cited in the source paper.”
- [`AhlbergHoffman.isShapeNorm_unique`](https://leanpool.github.io/lean-pool/LeanPool/FPPLimitShape/AhlbergHoffman/Statements/Main/IsShapeNormUnique.html#AhlbergHoffman.isShapeNorm_unique) (theorem; a main declaration), declared in [LeanPool/FPPLimitShape/AhlbergHoffman/Statements/Main/IsShapeNormUnique.lean, line 28](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FPPLimitShape/AhlbergHoffman/Statements/Main/IsShapeNormUnique.lean#L28): “Any two norms satisfying the almost sure passage-time asymptotic for the same probability measure on configurations are equal.” Its source, as the card gives it: “Armstrong–Bou-Rabee, Part I, Section 2, paragraph following (1.2).”

## Project

- Authors: Scott Armstrong, Ahmed Bou-Rabee.
- Source: *Geodesics and the limit shape in planar first-passage percolation*, [https://github.com/nitromannitol/FPP-Geodesics/blob/9e730be7ed4d18f8fbc5b5d78447c65f77e258cd/papers/simplified/Combined/paper.pdf](https://github.com/nitromannitol/FPP-Geodesics/blob/9e730be7ed4d18f8fbc5b5d78447c65f77e258cd/papers/simplified/Combined/paper.pdf).
- Project repository: [nitromannitol/FPP-Geodesics](https://github.com/nitromannitol/FPP-Geodesics), at commit [9e730be7](https://github.com/nitromannitol/FPP-Geodesics/tree/9e730be7ed4d18f8fbc5b5d78447c65f77e258cd).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60K35, 82B43.
- In Lean Pool: [LeanPool/FPPLimitShape](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FPPLimitShape), from the card [LeanPool/projects/first-passage-percolation-shape.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/first-passage-percolation-shape.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/first-passage-percolation-shape.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/first-passage-percolation-shape.yaml)
- [Lean Pool at 96955412: LeanPool/FPPLimitShape](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FPPLimitShape)
