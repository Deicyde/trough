---
declaration: theorem
origin: cited
lean: GraphIsoPalomar.gi_singleTape, GraphIsoPalomar.gi_coset_singleTape, GraphIsoPalomar.cosetWord_injective
statement: formalized
proof: formalized
---

# Babai's quasipolynomial-time graph isomorphism algorithm

> Formalizes a classification-free version of Babai's algorithm for simple graphs, adapting Pyber's arguments for the group-theoretic analysis. The project develops permutation-group algorithms with an explicit cost model, proves the correctness and quasipolynomial cost of the recursion, and compiles the programs to Mathlib's single-tape Turing machines. The resulting machines decide isomorphism and compute a coset describing all isomorphisms.

*Quoted from the card [LeanPool/projects/babai-graph-isomorphism.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/babai-graph-isomorphism.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`GraphIsoPalomar.gi_singleTape`](https://leanpool.github.io/lean-pool/LeanPool/GraphIso.html#GraphIsoPalomar.gi_singleTape) (theorem; a main declaration), declared in [LeanPool/GraphIso.lean, line 53](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GraphIso.lean#L53): “A fixed finite-state, finite-alphabet single-tape Turing machine decides isomorphism of simple graphs on n vertices in at most 2^(c (floor(log2 n) + 1)^8) transitions for a constant c.”
- [`GraphIsoPalomar.gi_coset_singleTape`](https://leanpool.github.io/lean-pool/LeanPool/GraphIso.html#GraphIsoPalomar.gi_coset_singleTape) (theorem; a main declaration), declared in [LeanPool/GraphIso.lean, line 81](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GraphIso.lean#L81): “A fixed single-tape Turing machine with the same form of time bound outputs either an indication of non-isomorphism or an isomorphism and generators for the associated subgroup, whose coset consists of all isomorphisms.”
- [`GraphIsoPalomar.cosetWord_injective`](https://leanpool.github.io/lean-pool/LeanPool/GraphIso.html#GraphIsoPalomar.cosetWord_injective) (theorem; a main declaration), declared in [LeanPool/GraphIso.lean, line 66](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GraphIso.lean#L66): “Distinct coset answers have distinct output words.”

## Project

- Authors: Troy Lee.
- Source: *Graph isomorphism in quasipolynomial time*, [arXiv:1512.03547](https://arxiv.org/abs/1512.03547).
- Project repository: [troyjlee/graph-iso-lean](https://github.com/troyjlee/graph-iso-lean), at commit [70d55e26](https://github.com/troyjlee/graph-iso-lean/tree/70d55e26b7fbf8a8725b5faf65c3372a2aa5c26a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C60, 20B40, 68Q25, 68R10.
- In Lean Pool: [LeanPool/GraphIso](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GraphIso), from the card [LeanPool/projects/babai-graph-isomorphism.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/babai-graph-isomorphism.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/babai-graph-isomorphism.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/babai-graph-isomorphism.yaml)
- [Lean Pool at babbe95b: LeanPool/GraphIso](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GraphIso)
