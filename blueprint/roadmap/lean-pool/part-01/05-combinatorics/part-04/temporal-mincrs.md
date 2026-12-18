---
declaration: theorem
origin: cited
lean: TemporalMinCRS.exists_simple_reachability_domination, TemporalMinCRS.exists_simple_optimal_solution
statement: formalized
proof: formalized
---

# Simple optimal solutions for temporal connectivity requirements

> Every finite temporal graph has a simple temporal replacement of no larger edge count that preserves all strict-journey reachabilities between distinct vertices. Hence every instance of Minimum Connectivity Requirement Satisfiability has a simple optimum. The proof simplifies ordered call lists by contracting a repeated pair and lifting a repeat-free list.

*Quoted from the card [LeanPool/projects/temporal-mincrs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/temporal-mincrs.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`TemporalMinCRS.exists_simple_reachability_domination`](https://leanpool.github.io/lean-pool/LeanPool/TemporalMinCRS/Results.html#TemporalMinCRS.exists_simple_reachability_domination) (theorem; a main declaration), declared in [LeanPool/TemporalMinCRS/Results.lean, line 19](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/TemporalMinCRS/Results.lean#L19): “Every finite temporal graph can be replaced by a simple temporal graph of at most the same size that preserves all strict-journey reachabilities between distinct vertices.” Its source, as the card gives it: “The reachability-domination statement of Theorem 1 on page 1 of Le’s registered note.”
- [`TemporalMinCRS.exists_simple_optimal_solution`](https://leanpool.github.io/lean-pool/LeanPool/TemporalMinCRS/Results.html#TemporalMinCRS.exists_simple_optimal_solution) (theorem; a main declaration), declared in [LeanPool/TemporalMinCRS/Results.lean, line 23](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/TemporalMinCRS/Results.lean#L23): “Every finite loopless request digraph has a minimum-edge temporal graph satisfying every request, with each unordered vertex pair appearing at most once.” Its source, as the card gives it: “The MinCRS consequence of Theorem 1 on page 1 of Le’s registered note. The problem is the final conjecture of Bellitto, Bouton Popper, Cauvi, Escoffier and Maistre-Matus in Section 5 (https://arxiv.org/html/2604.27227v1\#S5).”

## Project

- Authors: Linh V. H. Le.
- Source: *Every Instance of Minimum Connectivity Requirement Satisfiability Admits a Simple Optimal Solution*, [https://github.com/linh-math-proofs/bellitto-temporal-graphs-mincrs/blob/d09a55447da3cbac1a572bcda7858458934af086/NOTE.pdf](https://github.com/linh-math-proofs/bellitto-temporal-graphs-mincrs/blob/d09a55447da3cbac1a572bcda7858458934af086/NOTE.pdf).
- Project repository: [linh-math-proofs/bellitto-temporal-graphs-mincrs](https://github.com/linh-math-proofs/bellitto-temporal-graphs-mincrs), at commit [d09a5544](https://github.com/linh-math-proofs/bellitto-temporal-graphs-mincrs/tree/d09a55447da3cbac1a572bcda7858458934af086).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C82, 05C40, 68R10.
- In Lean Pool: [LeanPool/TemporalMinCRS](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/TemporalMinCRS), from the card [LeanPool/projects/temporal-mincrs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/temporal-mincrs.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/temporal-mincrs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/temporal-mincrs.yaml)
- [Lean Pool at 8288221d: LeanPool/TemporalMinCRS](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/TemporalMinCRS)
