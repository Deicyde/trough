---
declaration: theorem
origin: cited
lean: ComplexityBarriers.ProofComplexity.pnp_10d_er_proof_soundness, ComplexityBarriers.ProofComplexity.pnp_11b_php_resolution_width_lower_bound, ComplexityBarriers.ProofComplexity.pnp_12a_bsw_treelike_size_width, ComplexityBarriers.CircuitLowerBounds.pnp_14a_subdegree_boolean_disagreement_half, ComplexityBarriers.MetaBarriers.pnp_16a_natural_proofs_prf_barrier, ComplexityBarriers.MetaBarriers.pnp_17b_bgs_oracle_separation, ComplexityBarriers.MetaBarriers.pnp_18a_algebrization_low_degree_obstruction
statement: formalized
proof: formalized
---

# Proof Complexity, Polynomial Orthogonality, and Complexity Meta-Barriers

> Three tracks from chainsyncstore/lean4-complexity-adjudicator cover Extended Resolution and RUP soundness, a derived-clause width bound for the pigeonhole principle, and the leaf-count size-width tradeoff for tree-like Resolution with weakening. They also cover exact parity disagreement counts on the Boolean cube, a finite acceptance-rate bound, depth-bounded oracle decision trees, multilinear interpolation, and a finite-alphabet transcript collision.

*Quoted from the card [LeanPool/projects/complexity-barriers.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/complexity-barriers.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ComplexityBarriers.ProofComplexity.pnp_10d_er_proof_soundness`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/ProofComplexity.html#ComplexityBarriers.ProofComplexity.pnp_10d_er_proof_soundness) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/ProofComplexity.lean, line 417](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/ProofComplexity.lean#L417): “Extended Resolution steps (resolution, RUP, and fresh-variable OR/XOR extensions) preserve satisfiability. If the resulting database contains the empty clause, the input CNF is unsatisfiable.”
- [`ComplexityBarriers.ProofComplexity.pnp_11b_php_resolution_width_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/ProofComplexity.html#ComplexityBarriers.ProofComplexity.pnp_11b_php_resolution_width_lower_bound) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/ProofComplexity.lean, line 966](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/ProofComplexity.lean#L966): “For n at least 3, every Resolution refutation of the pigeonhole principle for n + 1 pigeons and n holes contains a derived clause of width at least ⌊n/3⌋ + 1.”
- [`ComplexityBarriers.ProofComplexity.pnp_12a_bsw_treelike_size_width`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/ProofComplexity.html#ComplexityBarriers.ProofComplexity.pnp_12a_bsw_treelike_size_width) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/ProofComplexity.lean, line 1449](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/ProofComplexity.lean#L1449): “If a CNF of maximum clause width at most w0 has a tree-like Resolution refutation with weakening and fewer than 2^d leaves, it has a tree-like Resolution refutation with weakening of width at most w0 + d. This is a leaf-count variant of Ben-Sasson and Wigderson's Theorem 3.3.”
- [`ComplexityBarriers.CircuitLowerBounds.pnp_14a_subdegree_boolean_disagreement_half`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/CircuitLowerBounds.html#ComplexityBarriers.CircuitLowerBounds.pnp_14a_subdegree_boolean_disagreement_half) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/CircuitLowerBounds.lean, line 461](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/CircuitLowerBounds.lean#L461): “For n at least 1, a real sum taking values in {−1, 1} agrees with n-bit parity on half the Boolean cube and disagrees on the other half, provided each summand is independent of at least one of the first n coordinates.”
- [`ComplexityBarriers.MetaBarriers.pnp_16a_natural_proofs_prf_barrier`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/MetaBarriers.html#ComplexityBarriers.MetaBarriers.pnp_16a_natural_proofs_prf_barrier) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/MetaBarriers.lean, line 65](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/MetaBarriers.lean#L65): “A fixed Boolean property that accepts at least a num/den fraction of all m-bit truth tables and rejects all members of a class C has acceptance-rate gap at least num/den when tested on any nonempty family F contained in C.”
- [`ComplexityBarriers.MetaBarriers.pnp_17b_bgs_oracle_separation`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/MetaBarriers.html#ComplexityBarriers.MetaBarriers.pnp_17b_bgs_oracle_separation) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/MetaBarriers.lean, line 400](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/MetaBarriers.lean#L400): “For an indexed family of adaptive Boolean oracle decision trees M(k,n) of depth at most n^k + k, some Boolean oracle B makes every index k fail at some length n to decide whether B accepts any Boolean word of length n.”
- [`ComplexityBarriers.MetaBarriers.pnp_18a_algebrization_low_degree_obstruction`](https://leanpool.github.io/lean-pool/LeanPool/ComplexityBarriers/MetaBarriers.html#ComplexityBarriers.MetaBarriers.pnp_18a_algebrization_low_degree_obstruction) (theorem; a main declaration), declared in [LeanPool/ComplexityBarriers/MetaBarriers.lean, line 561](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers/MetaBarriers.lean#L561): “If p^q < 2^(2^n), any map from n-input Boolean truth tables to length-q transcripts over an alphabet of size at most p gives two distinct tables the same transcript. Every output function of the transcript therefore gives the same output on both.”

## Project

- Authors: Chaos EMB.
- Source: [doi:10.1145/375827.375835](https://doi.org/10.1145/375827.375835).
- Project repository: [chainsyncstore/lean4-complexity-adjudicator](https://github.com/chainsyncstore/lean4-complexity-adjudicator), at commit [1d02fefc](https://github.com/chainsyncstore/lean4-complexity-adjudicator/tree/1d02fefc2868cc2a673107cfefd7d1a15411ebca).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 68Q15, 03F20, 68Q06.
- In Lean Pool: [LeanPool/ComplexityBarriers](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers), from the card [LeanPool/projects/complexity-barriers.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/complexity-barriers.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/complexity-barriers.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/complexity-barriers.yaml)
- [Lean Pool at 96955412: LeanPool/ComplexityBarriers](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ComplexityBarriers)
