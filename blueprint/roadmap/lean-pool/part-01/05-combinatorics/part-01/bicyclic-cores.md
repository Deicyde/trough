---
declaration: theorem
origin: cited
lean: BicyclicCores.containsBicycle_of_excess, BicyclicCores.allSubgraphsSparse_iff, BicyclicCores.not_containsBicycle_iff_endpoints
statement: formalized
proof: formalized
---

# Bicyclic cores and the three obstructions to pseudoforests

> A simple graph has at most as many edges as vertices in every finite subgraph if and only if it contains no figure eight, theta or dumbbell. The proof extracts a connected core of minimum degree two and decomposes it into paths and cycles. Hall's theorem then characterizes the same graphs by the existence of distinct incident vertices for their edges.

*Quoted from the card [LeanPool/projects/bicyclic-cores.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/bicyclic-cores.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BicyclicCores.containsBicycle_of_excess`](https://leanpool.github.io/lean-pool/LeanPool/BicyclicCores/Obstructions.html#BicyclicCores.containsBicycle_of_excess) (theorem; a main declaration), declared in [LeanPool/BicyclicCores/Obstructions.lean, line 38](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BicyclicCores/Obstructions.lean#L38): “Every finite simple graph with more edges than vertices contains a figure eight, a theta or a dumbbell as a subgraph.”
- [`BicyclicCores.allSubgraphsSparse_iff`](https://leanpool.github.io/lean-pool/LeanPool/BicyclicCores/Obstructions.html#BicyclicCores.allSubgraphsSparse_iff) (theorem; a main declaration), declared in [LeanPool/BicyclicCores/Obstructions.lean, line 45](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BicyclicCores/Obstructions.lean#L45): “Every finite subgraph of a possibly infinite simple graph has at most as many edges as vertices if and only if the ambient graph contains no figure eight, theta or dumbbell as a subgraph.”
- [`BicyclicCores.not_containsBicycle_iff_endpoints`](https://leanpool.github.io/lean-pool/LeanPool/BicyclicCores/Endpoints.html#BicyclicCores.not_containsBicycle_iff_endpoints) (theorem; a main declaration), declared in [LeanPool/BicyclicCores/Endpoints.lean, line 73](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BicyclicCores/Endpoints.lean#L73): “A simple graph contains no figure eight, theta or dumbbell exactly when one can choose an endpoint of every edge so that all choices are distinct.”

## Project

- Authors: buncho fais.
- Source: *Defining bicircular matroids in monadic logic* by Daryl Funk, Dillon Mayhew, Mike Newman, [arXiv:2005.04526](https://arxiv.org/abs/2005.04526).
- Mathematical source, as the card gives it: “Section 1 of arXiv:2005.04526v2, page 1, after Conjecture 1.1, recalls the three shapes of a bicycle. The formalization proves the corresponding edge-count criterion for subgraphs of simple graphs. The endpoint criterion follows from Mathlib's infinite Hall theorem.”
- The card's note on its source: “The public code reference is the contribution branch itself, https://github.com/skoll43/lean-pool/tree/skoll43/bicyclic-cores/LeanPool/BicyclicCores. The core classification adapts the contributor's earlier graph lemmas. The two equivalences are proved here.”
- Project repository: [skoll43/lean-pool](https://github.com/skoll43/lean-pool).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “AI agents wrote most of the Lean proofs. Codex adapted the graph modules and proved the obstruction and endpoint equivalences.”
- License: Apache-2.0.
- MSC2020: 05C38, 05C75.
- In Lean Pool: [LeanPool/BicyclicCores](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BicyclicCores), from the card [LeanPool/projects/bicyclic-cores.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/bicyclic-cores.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/bicyclic-cores.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/bicyclic-cores.yaml)
- [Lean Pool at 8288221d: LeanPool/BicyclicCores](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BicyclicCores)
