---
declaration: theorem
origin: cited
lean: TotalDominationError.WOW281.wellDefined, TotalDominationError.WOW281.maximumError, TotalDominationError.WOW281.violationOrders
statement: formalized
proof: formalized
---

# The largest error in Written on the Wall II, Problem 281

> For each vertex, measure the independence number of its open neighborhood in the complement graph and let f count the minimizers. On connected simple graphs of order n at least three, the sharp maximum of total domination number minus matching number minus f is max(0, floor((n-10)/3)). Counterexamples to Problem 281 exist precisely from order thirteen. Earlier work already gives counterexamples.

*Quoted from the card [LeanPool/projects/total-domination-error.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/total-domination-error.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`TotalDominationError.WOW281.wellDefined`](https://leanpool.github.io/lean-pool/LeanPool/TotalDominationError.html#TotalDominationError.WOW281.wellDefined) (theorem; a main declaration), declared in [LeanPool/TotalDominationError.lean, line 79](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TotalDominationError.lean#L79): “On every finite connected simple graph of order at least three, the total domination number, the matching number, the minimum over vertices of the local independence number in the complement, and its frequency exist and are jointly unique.” Its source, as the card gives it: “https://github.com/Ranbaixin/total-domination-error/blob/eebfe0958d0327cb1fd6578a4e377f99f54c1d25/Solution.lean (MaxInd.WOW281.wellDefined)”
- [`TotalDominationError.WOW281.maximumError`](https://leanpool.github.io/lean-pool/LeanPool/TotalDominationError.html#TotalDominationError.WOW281.maximumError) (theorem; a main declaration), declared in [LeanPool/TotalDominationError.lean, line 90](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TotalDominationError.lean#L90): “Take a connected simple graph of order n at least three. For each vertex take the independence number on its open neighborhood in the complement. Write f for the number of vertices attaining the smallest such value. The largest total domination number minus matching number minus f at order n equals max(0, floor((n-10)/3)). Every maximum is attained.” Its source, as the card gives it: “https://github.com/Ranbaixin/total-domination-error/blob/eebfe0958d0327cb1fd6578a4e377f99f54c1d25/Solution.lean (MaxInd.WOW281.maximumError)”
- [`TotalDominationError.WOW281.violationOrders`](https://leanpool.github.io/lean-pool/LeanPool/TotalDominationError.html#TotalDominationError.WOW281.violationOrders) (theorem; a main declaration), declared in [LeanPool/TotalDominationError.lean, line 105](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TotalDominationError.lean#L105): “Among orders of at least three, a connected simple graph violating Written on the Wall II Problem 281 exists exactly for orders at least thirteen.” Its source, as the card gives it: “https://github.com/Ranbaixin/total-domination-error/blob/eebfe0958d0327cb1fd6578a4e377f99f54c1d25/Solution.lean (MaxInd.WOW281.violationOrders)”

## Project

- Authors: Ran Baixin.
- Source: *The largest error in Written on the Wall II, Problem 281*.
- Project repository: [Ranbaixin/total-domination-error](https://github.com/Ranbaixin/total-domination-error), at commit [eebfe095](https://github.com/Ranbaixin/total-domination-error/tree/eebfe0958d0327cb1fd6578a4e377f99f54c1d25).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C69, 05C70, 05C35.
- In Lean Pool: [LeanPool/TotalDominationError](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TotalDominationError), from the card [LeanPool/projects/total-domination-error.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/total-domination-error.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/total-domination-error.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/total-domination-error.yaml)
- [Lean Pool at e17b2049: LeanPool/TotalDominationError](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/TotalDominationError)
