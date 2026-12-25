---
declaration: theorem
origin: cited
lean: SignedGraphBalance.balancedIffPartition, SignedGraphBalance.simpleCycleBalanced_and_selfLoopPos_iff_partition, SignedGraphBalance.isBalancedPartition_iff_exists_componentwise_flip
statement: formalized
proof: formalized
---

# Structural balance of signed graphs

> Generalizes Harary's balance theorem to signed undirected graphs on arbitrary vertex types, including graphs with self-loops. All closed walks have positive sign product exactly when every edge is positive within a part of a two-label partition and negative across parts. There is also a criterion using simple cycles and positive self-loops. Balanced labelings differ by an independent flip on each connected component.

*Quoted from the card [LeanPool/projects/signed-graph-balance.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/signed-graph-balance.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SignedGraphBalance.balancedIffPartition`](https://leanpool.github.io/lean-pool/LeanPool/SignedGraphBalance/Basic.html#SignedGraphBalance.balancedIffPartition) (theorem; a main declaration), declared in [LeanPool/SignedGraphBalance/Basic.lean, line 292](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SignedGraphBalance/Basic.lean#L292): “In a signed undirected graph on any vertex type, allowing self-loops, every closed walk has positive sign product if and only if the vertices admit a Boolean labeling with positive edges within labels and negative edges across labels.” Its source, as the card gives it: “https://github.com/cpsbvbng26-dotcom/lean-all-papers/blob/078b8df12a93d07c38c15a04c83d1de4e530a8d8/LeanAllPapers/StructuralBalance.lean\#L289”
- [`SignedGraphBalance.simpleCycleBalanced_and_selfLoopPos_iff_partition`](https://leanpool.github.io/lean-pool/LeanPool/SignedGraphBalance/CycleBalance.html#SignedGraphBalance.simpleCycleBalanced_and_selfLoopPos_iff_partition) (theorem; a main declaration), declared in [LeanPool/SignedGraphBalance/CycleBalance.lean, line 554](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SignedGraphBalance/CycleBalance.lean#L554): “A balanced partition exists if and only if every simple cycle of length at least three and every self-loop have positive sign product.” Its source, as the card gives it: “https://github.com/cpsbvbng26-dotcom/lean-all-papers/blob/078b8df12a93d07c38c15a04c83d1de4e530a8d8/LeanAllPapers/StructuralBalanceExt.lean\#L576”
- [`SignedGraphBalance.isBalancedPartition_iff_exists_componentwise_flip`](https://leanpool.github.io/lean-pool/LeanPool/SignedGraphBalance/CycleBalance.html#SignedGraphBalance.isBalancedPartition_iff_exists_componentwise_flip) (theorem; a main declaration), declared in [LeanPool/SignedGraphBalance/CycleBalance.lean, line 766](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SignedGraphBalance/CycleBalance.lean#L766): “Relative to a fixed balanced labeling, the other balanced labelings are precisely the labelings obtained by independently flipping components.” Its source, as the card gives it: “https://github.com/cpsbvbng26-dotcom/lean-all-papers/blob/078b8df12a93d07c38c15a04c83d1de4e530a8d8/LeanAllPapers/StructuralBalanceExt.lean\#L776”

## Project

- Authors: Takuya Nemoto.
- Source: *On the notion of balance of a signed graph* by Frank Harary, [doi:10.1307/mmj/1028989917](https://doi.org/10.1307/mmj/1028989917).
- Project repository: [cpsbvbng26-dotcom/lean-all-papers](https://github.com/cpsbvbng26-dotcom/lean-all-papers), at commit [078b8df1](https://github.com/cpsbvbng26-dotcom/lean-all-papers/tree/078b8df12a93d07c38c15a04c83d1de4e530a8d8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C22.
- In Lean Pool: [LeanPool/SignedGraphBalance](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SignedGraphBalance), from the card [LeanPool/projects/signed-graph-balance.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/signed-graph-balance.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/signed-graph-balance.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/signed-graph-balance.yaml)
- [Lean Pool at 51313807: LeanPool/SignedGraphBalance](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/SignedGraphBalance)
