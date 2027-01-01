---
declaration: theorem
origin: cited
lean: LabelTransversal.full_after_deleting_internal_arcs, LabelTransversal.full_on_partition, LabelAll.finite_threshold
statement: formalized
proof: formalized
---

# Fault thresholds for simple paths with prescribed values

> A directed traversal acts by a binary relation on a set of values. Fullness means that simple paths between every ordered pair of distinct vertices realize every output. Testing all transversals permits deletion of every within-part traversal. The finite results give an exact test under vertex faults and a sharp threshold for mixed failures of vertices and names shared by traversals with common unordered endpoints.

*Quoted from the card [LeanPool/projects/labelled-path-thresholds.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/labelled-path-thresholds.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LabelTransversal.full_after_deleting_internal_arcs`](https://leanpool.github.io/lean-pool/LeanPool/LabelledPathThresholds/LabelTransversal.html#LabelTransversal.full_after_deleting_internal_arcs) (theorem; a main declaration), declared in [LeanPool/LabelledPathThresholds/LabelTransversal.lean, line 252](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LabelledPathThresholds/LabelTransversal.lean#L252): “Each directed traversal carries a binary relation on a common value set. A vertex-simple path produces a value by composing these relations backwards from a fixed terminal value. Fullness requires every value for every ordered pair of distinct surviving vertices. For any partition into at least two nonempty parts, fullness on all transversals implies fullness after deleting all within-part traversals. The network may be infinite.” Its source, as the card gives it: “https://github.com/Ranbaixin/labelled-path-thresholds/blob/f32a93e0aa01b5bb36c91b95187157b51051a814/LabelTransversal.lean\#L240-L249”
- [`LabelTransversal.full_on_partition`](https://leanpool.github.io/lean-pool/LeanPool/LabelledPathThresholds/LabelFaults.html#LabelTransversal.full_on_partition) (theorem; a main declaration), declared in [LeanPool/LabelledPathThresholds/LabelFaults.lean, line 220](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LabelledPathThresholds/LabelFaults.lean#L220): “In a network on n vertices with n at least f+2, suppose that every deletion of exactly f vertices leaves fullness. Any survivor set meeting at least n-f parts of a partition retains fullness using only traversals between parts.” Its source, as the card gives it: “https://github.com/Ranbaixin/labelled-path-thresholds/blob/f32a93e0aa01b5bb36c91b95187157b51051a814/LabelFaults.lean\#L211-L252”
- [`LabelAll.finite_threshold`](https://leanpool.github.io/lean-pool/LeanPool/LabelledPathThresholds/LabelAll.html#LabelAll.finite_threshold) (theorem; a main declaration), declared in [LeanPool/LabelledPathThresholds/LabelAll.lean, line 381](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LabelledPathThresholds/LabelAll.lean#L381): “For n at least two and a finite set of traversals, each failure name groups traversals with the same unordered endpoints. The least total number of vertices and names whose deletion destroys fullness equals min(v,n-2+mu). Here v is the least destructive vertex count or infinity and mu is the minimum number of distinct direct names realizing one query. A budget is safe exactly when it is smaller than this value.” Its source, as the card gives it: “https://github.com/Ranbaixin/labelled-path-thresholds/blob/f32a93e0aa01b5bb36c91b95187157b51051a814/LabelAll.lean\#L374-L391”

## Project

- Authors: Ran Baixin.
- Source: *Fault thresholds for simple paths with prescribed values*.
- Project repository: [Ranbaixin/labelled-path-thresholds](https://github.com/Ranbaixin/labelled-path-thresholds), at commit [f32a93e0](https://github.com/Ranbaixin/labelled-path-thresholds/tree/f32a93e0aa01b5bb36c91b95187157b51051a814).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C40, 05C20.
- In Lean Pool: [LeanPool/LabelledPathThresholds](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LabelledPathThresholds), from the card [LeanPool/projects/labelled-path-thresholds.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/labelled-path-thresholds.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/labelled-path-thresholds.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/labelled-path-thresholds.yaml)
- [Lean Pool at e17b2049: LeanPool/LabelledPathThresholds](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LabelledPathThresholds)
