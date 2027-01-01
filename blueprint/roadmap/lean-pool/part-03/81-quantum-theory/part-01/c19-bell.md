---
declaration: theorem
origin: cited
lean: C19Bell.Trial.separated, C19Bell.memory_bound, C19Bell.CommonTurn.invariant_iff, C19Bell.CommonTurn.unique_project, C19Bell.Origin.verdict, C19Bell.FixedPair.law, C19Bell.FixedPair.ceiling, C19Bell.FixedPair.bell, C19Bell.FixedPair.example_family
statement: formalized
proof: formalized
---

# Bell bounds and singlet correlations from cubical spin readouts

> A single freely evolving C19 history with two unequal launch energies yields a nonzero alternating two-layer record. The normalized joint spin readout has balanced marginals and correlation equal to the negative dot product. Its sharp CHSH magnitude is twice the square root of two. Bounded readings from separated local histories under one common preparation average have CHSH magnitude at most two. This comparison does not derive separated detector outcomes from joint weights.

*Quoted from the card [LeanPool/projects/c19-bell.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-bell.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 9 main results, each with its informal statement quoted from the card. The scan finds 9 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Bell.Trial.separated`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Bound.html#C19Bell.Trial.separated) (theorem; a main declaration), declared in [LeanPool/C19Bell/Bound.lean, line 88](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Bound.lean#L88): “When remote choices leave both starting layers unchanged throughout the local past, the entire local record is independent of the remote setting.”
- [`C19Bell.memory_bound`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Bound.html#C19Bell.memory_bound) (theorem; a main declaration), declared in [LeanPool/C19Bell/Bound.lean, line 191](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Bound.lean#L191): “For arbitrary bounded local meters with memory, one common positive normalized average on the preparations gives absolute CHSH score at most two.”
- [`C19Bell.CommonTurn.invariant_iff`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Rotations.html#C19Bell.CommonTurn.invariant_iff) (theorem; a main declaration), declared in [LeanPool/C19Bell/Rotations.lean, line 157](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Rotations.lean#L157): “Every nonzero table whose line is preserved by all simultaneous cubical spin turns is a singlet, and conversely.”
- [`C19Bell.CommonTurn.unique_project`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Projection.html#C19Bell.CommonTurn.unique_project) (theorem; a main declaration), declared in [LeanPool/C19Bell/Projection.lean, line 119](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Projection.lean#L119): “Exactly one equivariant linear projection selects the invariant tables and fixes them pointwise.”
- [`C19Bell.Origin.verdict`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Origin.html#C19Bell.Origin.verdict) (theorem; a main declaration), declared in [LeanPool/C19Bell/Origin.lean, line 289](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Origin.lean#L289): “For unequal launch energies and a positive step, the alternating readout has the same singlet ray before and after the update. The nonlinear cross term changes the matter sample but leaves its alternating readout unchanged.”
- [`C19Bell.FixedPair.law`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Table.html#C19Bell.FixedPair.law) (theorem; a main declaration), declared in [LeanPool/C19Bell/Table.lean, line 91](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Table.lean#L91): “For every pair of nonzero analyzer spinors the four normalized weights are nonnegative, sum to one and have balanced marginals. Their signed correlation is the negative dot product of the axes.”
- [`C19Bell.FixedPair.ceiling`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Table.html#C19Bell.FixedPair.ceiling) (theorem; a main declaration), declared in [LeanPool/C19Bell/Table.lean, line 150](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Table.lean#L150): “The absolute CHSH score for all such settings is at most twice the square root of two.”
- [`C19Bell.FixedPair.bell`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Comparison.html#C19Bell.FixedPair.bell) (theorem; a main declaration), declared in [LeanPool/C19Bell/Comparison.lean, line 81](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Comparison.lean#L81): “Fixed settings attain the negative extremal score for every positive step and every pair of distinct shell energies. Every separated comparison misses at least one entry by at least half the difference between the square root of two and one.”
- [`C19Bell.FixedPair.example_family`](https://leanpool.github.io/lean-pool/LeanPool/C19Bell/Comparison.html#C19Bell.FixedPair.example_family) (theorem; a main declaration), declared in [LeanPool/C19Bell/Comparison.lean, line 98](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell/Comparison.lean#L98): “An explicit family of launch momenta realizes the comparison at every positive step.”

## Project

- Authors: G. D. Partin.
- Source: *LeanBellDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanBellDerivation](https://github.com/gpartin/LeanBellDerivation), at commit [cbc5b2f4](https://github.com/gpartin/LeanBellDerivation/tree/cbc5b2f421c5ef5e0031e671ea9608c8883d2705).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81P45, 81Q05.
- In Lean Pool: [LeanPool/C19Bell](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell), from the card [LeanPool/projects/c19-bell.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-bell.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-bell.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-bell.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Bell](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Bell)
