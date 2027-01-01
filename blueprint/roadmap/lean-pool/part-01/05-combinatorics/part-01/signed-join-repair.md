---
declaration: theorem
origin: cited
lean: ClosureOriginal.exact_repair, ClosureBlockProof.block_transform_spec
statement: formalized
proof: formalized
---

# A quotient product for the six-state Hamiltonian-cycle join

> For the six-state join of Włodarczyk, raw signed union preserves legal support for all legal table pairs only on the empty bag. Folding 110 into 010 gives the multiplication computed by the block transform. After inversion, selection by the total first-set size recovers the disjoint join. These identities repair the closure step following equation (13) in Appendix C, without challenging the counting bound.

*Quoted from the card [LeanPool/projects/signed-join-repair.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/signed-join-repair.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ClosureOriginal.exact_repair`](https://leanpool.github.io/lean-pool/LeanPool/SignedJoinRepair/ClosureOriginal.html#ClosureOriginal.exact_repair) (theorem; a main declaration), declared in [LeanPool/SignedJoinRepair/ClosureOriginal.lean, line 101](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SignedJoinRepair/ClosureOriginal.lean#L101): “For every finite bag, the raw signed union product takes all legally supported integer tables to legal support exactly when the bag is empty. Folding the output gives the quotient product for arbitrary inputs. For legal inputs the block calculation returns that folded output.” Its source, as the card gives it: “https://github.com/Ranbaixin/signed-join-repair/blob/d8462c1f6baccafcad6edc975c730dae4d623938/ClosureOriginal.lean (ClosureOriginal.exact_repair)”
- [`ClosureBlockProof.block_transform_spec`](https://leanpool.github.io/lean-pool/LeanPool/SignedJoinRepair/ClosureBlockProof.html#ClosureBlockProof.block_transform_spec) (theorem; a main declaration), declared in [LeanPool/SignedJoinRepair/ClosureBlockProof.lean, line 155](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SignedJoinRepair/ClosureBlockProof.lean#L155): “On the specified domains, the integer block transform has a two-sided inverse. It respects the quotient product. Direct multiplication in block coordinates followed by inversion gives that product on legally supported tables. Rank filtering after inversion recovers the disjoint join, separately for every pair of ranks and in the sum over ranks.” Its source, as the card gives it: “https://github.com/Ranbaixin/signed-join-repair/blob/d8462c1f6baccafcad6edc975c730dae4d623938/ClosureBlockProof.lean (ClosureBlockProof.block_transform_spec)”

## Project

- Authors: Ran Baixin.
- Source: *A quotient product for the six-state Hamiltonian-cycle join*.
- Project repository: [Ranbaixin/signed-join-repair](https://github.com/Ranbaixin/signed-join-repair), at commit [d8462c1f](https://github.com/Ranbaixin/signed-join-repair/tree/d8462c1f6baccafcad6edc975c730dae4d623938).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C45, 05C85.
- In Lean Pool: [LeanPool/SignedJoinRepair](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SignedJoinRepair), from the card [LeanPool/projects/signed-join-repair.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/signed-join-repair.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/signed-join-repair.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/signed-join-repair.yaml)
- [Lean Pool at e17b2049: LeanPool/SignedJoinRepair](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SignedJoinRepair)
