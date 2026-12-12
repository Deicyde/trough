---
declaration: theorem
origin: cited
lean: HilbertInvariantSubspace.exists_no_invariant_subspace, HilbertInvariantSubspace.not_ISP, HilbertInvariantSubspace.exists_on_separable_hilbert_space
statement: formalized
proof: formalized
---

# A counterexample to the invariant subspace problem on ℓ²

> Constructs a bounded complex-linear operator on ℓ²(ℕ, ℂ) whose only closed invariant subspaces are zero and the whole space. The construction uses cyclic nilpotent operators on finite-dimensional blocks, polynomial multiplier estimates, and a tower of compatible isometric embeddings. The result gives a negative answer to the invariant subspace problem for separable infinite-dimensional complex Hilbert spaces.

*Quoted from the card [LeanPool/projects/hilbert-invariant-subspace.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/hilbert-invariant-subspace.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`HilbertInvariantSubspace.exists_no_invariant_subspace`](https://leanpool.github.io/lean-pool/LeanPool/HilbertInvariantSubspace/Main.html#HilbertInvariantSubspace.exists_no_invariant_subspace) (theorem; a main declaration), declared in [LeanPool/HilbertInvariantSubspace/Main.lean, line 43](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HilbertInvariantSubspace/Main.lean#L43): “Some bounded complex-linear operator on the space of square-summable complex sequences leaves only the zero and full closed subspaces invariant.” Its source, as the card gives it: “Theorem 1.1 on ℓ²(ℕ, ℂ).”
- [`HilbertInvariantSubspace.not_ISP`](https://leanpool.github.io/lean-pool/LeanPool/HilbertInvariantSubspace/Solution.html#HilbertInvariantSubspace.not_ISP) (theorem; a main declaration), declared in [LeanPool/HilbertInvariantSubspace/Solution.lean, line 31](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HilbertInvariantSubspace/Solution.lean#L31): “It is false that every bounded operator on every separable infinite-dimensional complex Hilbert space has a nontrivial proper closed invariant subspace.” Its source, as the card gives it: “Negative answer described in the introduction, obtained by applying Theorem 1.1 to the separable infinite-dimensional Hilbert space ℓ²(ℕ, ℂ).”
- [`HilbertInvariantSubspace.exists_on_separable_hilbert_space`](https://leanpool.github.io/lean-pool/LeanPool/HilbertInvariantSubspace/Main.html#HilbertInvariantSubspace.exists_on_separable_hilbert_space) (theorem; a main declaration), declared in [LeanPool/HilbertInvariantSubspace/Main.lean, line 87](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HilbertInvariantSubspace/Main.lean#L87): “There is a separable infinite-dimensional complex Hilbert space and a bounded operator on it with only trivial closed invariant subspaces.” Its source, as the card gives it: “Theorem 1.1 provides the witness on ℓ². The upstream Solution.lean declaration hilbert_space_form gives the explicit existential formulation.”

## Project

- Authors: Claude (Anthropic).
- Source: *A counterexample to the invariant subspace problem on ℓ²*, [https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf).
- Project repository: [anthropics/formal-math](https://github.com/anthropics/formal-math), at commit [6bb031d7](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 47A15, 46C05.
- In Lean Pool: [LeanPool/HilbertInvariantSubspace](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HilbertInvariantSubspace), from the card [LeanPool/projects/hilbert-invariant-subspace.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/hilbert-invariant-subspace.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/hilbert-invariant-subspace.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/hilbert-invariant-subspace.yaml)
- [Lean Pool at 96955412: LeanPool/HilbertInvariantSubspace](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HilbertInvariantSubspace)
