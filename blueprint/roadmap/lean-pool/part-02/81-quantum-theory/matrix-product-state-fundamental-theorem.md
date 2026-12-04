---
declaration: theorem
origin: cited
lean: MPSTensor.fundamentalTheorem_equal_afterBlocking_unconditional, MPSTensor.fundamentalTheorem_proportional_afterBlocking_unconditional, MPSTensor.exists_common_blockInjective_bnt_presentations_pair
statement: formalized
proof: formalized
---

# The after-blocking fundamental theorem for matrix product states

> Matrix product tensors that agree on all positive-length vectors, or whose vectors are eventually proportional with nonzero scalars, admit compatible block decompositions after a common blocking. Nonempty decompositions are left-canonical. In the proportional case the sectors match up to unit phases and unitary conjugation, and each sufficiently large length has one nonzero scalar relating the coefficients after correction by the corresponding powers of the sector phases. In the equality case the decompositions have matching sector dimensions and copy multiplicities. Sector phases compensate the corresponding copy weights, and a global unitary conjugates the assembled decompositions. The project includes the matrix, spectral and quantum channel lemmas used to construct the decomposition.

*Quoted from the card [LeanPool/projects/matrix-product-state-fundamental-theorem.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/matrix-product-state-fundamental-theorem.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MPSTensor.fundamentalTheorem_equal_afterBlocking_unconditional`](https://leanpool.github.io/lean-pool/LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.html#MPSTensor.fundamentalTheorem_equal_afterBlocking_unconditional) (theorem; a main declaration), declared in [LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.lean, line 700](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.lean#L700): “Tensors with equal positive-length matrix product vectors admit canonical decompositions after a common blocking, with matched copy weights up to sector phases and a global unitary gauge.” Its source, as the card gives it: “arXiv:2011.12127, Section IV, Corollary IV.5, combined with the after-blocking construction of arXiv:1606.00608, Proposition 2.4”
- [`MPSTensor.fundamentalTheorem_proportional_afterBlocking_unconditional`](https://leanpool.github.io/lean-pool/LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.html#MPSTensor.fundamentalTheorem_proportional_afterBlocking_unconditional) (theorem; a main declaration), declared in [LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.lean, line 587](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.lean#L587): “Eventual proportionality with nonzero scalars gives common-blocked decompositions whose sectors match by unitary conjugation up to sector-dependent unit phases. At each sufficiently large blocked length, one nonzero scalar relates the matched coefficients after multiplying each coefficient on the second side by its sector phase raised to that length.” Its source, as the card gives it: “arXiv:2011.12127, Section IV, Theorem IV.4, extended to eventual proportionality with canonical forms constructed after blocking”
- [`MPSTensor.exists_common_blockInjective_bnt_presentations_pair`](https://leanpool.github.io/lean-pool/LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.html#MPSTensor.exists_common_blockInjective_bnt_presentations_pair) (theorem; a main declaration), declared in [LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.lean, line 471](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/MatrixProductStateFundamentalTheorem/TNLean/MPS/FundamentalTheorem/Sectors/AfterBlockingUnconditional.lean#L471): “Arbitrary pairs of tensors admit a common blocking length with simultaneous one-site block injectivity and pairwise trace separation.” Its source, as the card gives it: “arXiv:1606.00608, Propositions 2.4, 2.7 and 2.9, adapted to a common blocking for two tensors”

## Project

- Authors: Sirui Lu, TNLean contributors, QICLean contributors.
- Source: *Multi-agent Autoformalization of Tensor Network Theory*, [arXiv:2607.07857](https://arxiv.org/abs/2607.07857), [https://github.com/LionSR/TNLean/pull/11172](https://github.com/LionSR/TNLean/pull/11172).
- Project repository: [LionSR/TNLean](https://github.com/LionSR/TNLean), at commit [ba3f53dd](https://github.com/LionSR/TNLean/tree/ba3f53dd916e8a038b9b45bacd15c1a9e1c16ae2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P45, 15B48.
- In Lean Pool: [LeanPool/MatrixProductStateFundamentalTheorem](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/MatrixProductStateFundamentalTheorem), from the card [LeanPool/projects/matrix-product-state-fundamental-theorem.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/matrix-product-state-fundamental-theorem.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/matrix-product-state-fundamental-theorem.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/matrix-product-state-fundamental-theorem.yaml)
- [Lean Pool at babbe95b: LeanPool/MatrixProductStateFundamentalTheorem](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/MatrixProductStateFundamentalTheorem)
