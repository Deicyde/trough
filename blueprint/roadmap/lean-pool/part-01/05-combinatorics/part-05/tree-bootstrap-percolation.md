---
declaration: theorem
origin: cited
lean: FMS2311C83.quadratic_tree_bootstrap, FMS2311C83.not_treeBootstrapConjecture
statement: formalized
proof: formalized
---

# Quadratic running times for tree bootstrap percolation

> Constructs a tree and starting graphs with exact bootstrap running time ⌊mk/2⌋ for coprime m, k ≥ 3. Colored ladders control when new edges appear, leaf attachments remove the colors, and the corona lift realizes the same running time at every sufficiently large host order. The construction refutes Fabian, Morris and Szabó's conjectured eventual bound of t − 1.

*Quoted from the card [LeanPool/projects/tree-bootstrap-percolation.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/tree-bootstrap-percolation.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`FMS2311C83.quadratic_tree_bootstrap`](https://leanpool.github.io/lean-pool/LeanPool/TreeBootstrapPercolation/Result.html#FMS2311C83.quadratic_tree_bootstrap) (theorem; a main declaration), declared in [LeanPool/TreeBootstrapPercolation/Result.lean, line 25](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TreeBootstrapPercolation/Result.lean#L25): “For coprime m, k ≥ 3 there is a tree T on 60m + 336k vertices such that every host order n at least 60m + 336k admits a starting graph whose T-bootstrap process stabilizes after exactly ⌊mk/2⌋ rounds.” Its source, as the card gives it: “Le's research note, Theorem 1.1(2), in the case of three additional leaves per vertex.”
- [`FMS2311C83.not_treeBootstrapConjecture`](https://leanpool.github.io/lean-pool/LeanPool/TreeBootstrapPercolation/Result.html#FMS2311C83.not_treeBootstrapConjecture) (theorem; a main declaration), declared in [LeanPool/TreeBootstrapPercolation/Result.lean, line 93](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TreeBootstrapPercolation/Result.lean#L93): “The conjectured eventual bound of t − 1 for every t-vertex tree is false. Le's construction supplies a counterexample at every sufficiently large host order.” Its source, as the card gives it: “Le's research note, Corollary 1.2, the refutation of Conjecture 8.3 in arXiv:2311.18786v2.”

## Project

- Authors: Linh V. H. Le.
- Source: *Quadratic running times for tree bootstrap percolation*.
- Project repository: [linh-math-proofs/fabian-morris-szabo-2311-18786-c83](https://github.com/linh-math-proofs/fabian-morris-szabo-2311-18786-c83), at commit [696b09ec](https://github.com/linh-math-proofs/fabian-morris-szabo-2311-18786-c83/tree/696b09ec74f66ea652a37bfeadc40857f8683b20).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C35, 05C05.
- In Lean Pool: [LeanPool/TreeBootstrapPercolation](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TreeBootstrapPercolation), from the card [LeanPool/projects/tree-bootstrap-percolation.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/tree-bootstrap-percolation.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/tree-bootstrap-percolation.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/tree-bootstrap-percolation.yaml)
- [Lean Pool at e17b2049: LeanPool/TreeBootstrapPercolation](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TreeBootstrapPercolation)
