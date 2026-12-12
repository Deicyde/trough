---
declaration: theorem
origin: cited
lean: ReadL1.invariant_subspace_problem_l1, ReadL1.norm_readOp_le, ReadL1.theorem7Hyp_dRead
statement: formalized
proof: formalized
---

# Read's invariant-subspace counterexample on complex ℓ¹

> Constructs a bounded linear operator on the complex Banach space ℓ¹ with no nontrivial closed invariant subspace. The proof follows Wiesław Śliwa's explicit form of Charles Read's construction. It verifies a concrete growth sequence, constructs the operator first on finitely supported sequences, and proves that every nonzero vector is cyclic. The development includes the bounded extension from coordinate images, polynomial truncation estimates, and the finite-rank projections used in the proof.

*Quoted from the card [LeanPool/projects/read-l1.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/read-l1.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ReadL1.invariant_subspace_problem_l1`](https://leanpool.github.io/lean-pool/LeanPool/ReadL1/Main.html#ReadL1.invariant_subspace_problem_l1) (theorem; a main declaration), declared in [LeanPool/ReadL1/Main.lean, line 31](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ReadL1/Main.lean#L31): “A bounded complex-linear operator on ℓ¹ has no closed invariant subspace other than zero and the whole space.”
- [`ReadL1.norm_readOp_le`](https://leanpool.github.io/lean-pool/LeanPool/ReadL1/Operator.html#ReadL1.norm_readOp_le) (theorem; a main declaration), declared in [LeanPool/ReadL1/Operator.lean, line 64](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ReadL1/Operator.lean#L64): “Under the construction's growth inequalities, the operator extending Śliwa's rule for the finitely supported vectors has norm at most eight.”
- [`ReadL1.theorem7Hyp_dRead`](https://leanpool.github.io/lean-pool/LeanPool/ReadL1/Explicit.html#ReadL1.theorem7Hyp_dRead) (theorem; a main declaration), declared in [LeanPool/ReadL1/Explicit.lean, line 397](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ReadL1/Explicit.lean#L397): “A concrete sequence satisfies all the growth inequalities used in the cyclicity proof.”

## Project

- Authors: Zayn Blore.
- Source: *An explicit example concerning the invariant subspace problem for Banach spaces*, [doi:10.1216/RMJ-2010-40-2-627](https://doi.org/10.1216/RMJ-2010-40-2-627).
- Project repository: [zblore/fc-read-l1](https://github.com/zblore/fc-read-l1), at commit [e8f632e2](https://github.com/zblore/fc-read-l1/tree/e8f632e26409119168b0b57c3e20ab0510c1a914).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 47A15, 46B45.
- In Lean Pool: [LeanPool/ReadL1](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ReadL1), from the card [LeanPool/projects/read-l1.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/read-l1.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/read-l1.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/read-l1.yaml)
- [Lean Pool at 96955412: LeanPool/ReadL1](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ReadL1)
