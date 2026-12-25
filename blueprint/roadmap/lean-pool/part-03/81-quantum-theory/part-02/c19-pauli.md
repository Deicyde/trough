---
declaration: theorem
origin: cited
lean: C19Pauli.optimal_factor, C19Pauli.corner_action, C19Pauli.action_gap, C19Pauli.action_uncertainty, C19Pauli.corner_sum, C19Pauli.action_sharp
statement: formalized
proof: formalized
---

# Sharp spin uncertainty for cubical Dirac packets

> Sharp spin uncertainty bounds for the cubical Dirac readout. On a periodic cubic C19 lattice of positive side length, the two spatially averaged spin weights along a unit axis sum to the V3.7 action phase pairing for a nonzero preparation on the quadratic mass-19 positive-frequency shell. Both eight-corner embeddings preserve the normalized readings. An exact covariance identity gives bounds for pairs of unit axes, and both rest polarizations attain the minimum three-axis variance sum of one half.

*Quoted from the card [LeanPool/projects/c19-pauli.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-pauli.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Pauli.optimal_factor`](https://leanpool.github.io/lean-pool/LeanPool/C19Pauli/Basic.html#C19Pauli.optimal_factor) (theorem; a main declaration), declared in [LeanPool/C19Pauli/Basic.lean, line 325](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli/Basic.lean#L325): “The best universal coefficient in the three cyclic product inequalities for finite spinor windows of positive total intensity is one half.”
- [`C19Pauli.corner_action`](https://leanpool.github.io/lean-pool/LeanPool/C19Pauli/Measured.html#C19Pauli.corner_action) (theorem; a main declaration), declared in [LeanPool/C19Pauli/Measured.lean, line 146](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli/Measured.lean#L146): “For a nonzero periodic preparation and a unit axis, each corner embedding gives the same normalized two-channel weights. The two fractions are nonnegative and sum to one.”
- [`C19Pauli.action_gap`](https://leanpool.github.io/lean-pool/LeanPool/C19Pauli/Measured.html#C19Pauli.action_gap) (theorem; a main declaration), declared in [LeanPool/C19Pauli/Measured.lean, line 51](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli/Measured.lean#L51): “For a nonzero periodic preparation and any pair of unit axes, the covariance inequality has an exact gap determined by the total polarization.”
- [`C19Pauli.action_uncertainty`](https://leanpool.github.io/lean-pool/LeanPool/C19Pauli/Measured.html#C19Pauli.action_uncertainty) (theorem; a main declaration), declared in [LeanPool/C19Pauli/Measured.lean, line 44](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli/Measured.lean#L44): “For a nonzero periodic preparation, the product of the spreads along two unit axes bounds half the absolute spin mean along their cross product.”
- [`C19Pauli.corner_sum`](https://leanpool.github.io/lean-pool/LeanPool/C19Pauli/Measured.html#C19Pauli.corner_sum) (theorem; a main declaration), declared in [LeanPool/C19Pauli/Measured.lean, line 171](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli/Measured.lean#L171): “For a nonzero periodic preparation, the three coordinate variances sum to at least one half in either eight-corner representation.”
- [`C19Pauli.action_sharp`](https://leanpool.github.io/lean-pool/LeanPool/C19Pauli/Measured.html#C19Pauli.action_sharp) (theorem; a main declaration), declared in [LeanPool/C19Pauli/Measured.lean, line 112](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli/Measured.lean#L112): “Both rest polarizations attain the three-axis minimum on every periodic cubic C19 lattice of positive side length.”

## Project

- Authors: G. D. Partin.
- Source: *LeanPauliDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanPauliDerivation](https://github.com/gpartin/LeanPauliDerivation), at commit [4c0db710](https://github.com/gpartin/LeanPauliDerivation/tree/4c0db710ca5829745667ab531051e2e2903c5713).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81P15, 81R05.
- In Lean Pool: [LeanPool/C19Pauli](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli), from the card [LeanPool/projects/c19-pauli.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-pauli.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/c19-pauli.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-pauli.yaml)
- [Lean Pool at 51313807: LeanPool/C19Pauli](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Pauli)
