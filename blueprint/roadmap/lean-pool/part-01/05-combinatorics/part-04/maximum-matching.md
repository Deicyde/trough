---
declaration: theorem
origin: cited
lean: MaximumMatching.Search.blockingPhase_shortestBlocking, MaximumMatching.Search.maximumMatching_isMaximum
statement: formalized
proof: formalized
---

# Verified blocking phases for maximum matching

> Implements maximum-cardinality matching in finite simple graphs on Fin n. Each nonempty blocking phase finds a maximal family of vertex-disjoint shortest augmenting paths. The executable phase driver uses blossom contraction, double depth-first search and path recovery, and returns a maximum matching.

*Quoted from the card [LeanPool/projects/maximum-matching.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/maximum-matching.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MaximumMatching.Search.blockingPhase_shortestBlocking`](https://leanpool.github.io/lean-pool/LeanPool/MaximumMatching/BlockingPhase.html#MaximumMatching.Search.blockingPhase_shortestBlocking) (theorem; a main declaration), declared in [LeanPool/MaximumMatching/BlockingPhase.lean, line 766](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MaximumMatching/BlockingPhase.lean#L766): “A nonempty concrete phase returns a maximal family of vertex-disjoint augmenting paths having the shortest augmenting length in the input matching.” Its source, as the card gives it: “Section 3.1 (The Blocking-Phase Contract) of the accompanying paper.”
- [`MaximumMatching.Search.maximumMatching_isMaximum`](https://leanpool.github.io/lean-pool/LeanPool/MaximumMatching/BlockingPhase.html#MaximumMatching.Search.maximumMatching_isMaximum) (theorem; a main declaration), declared in [LeanPool/MaximumMatching/BlockingPhase.lean, line 781](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MaximumMatching/BlockingPhase.lean#L781): “For every finite simple graph on Fin n with decidable adjacency, the executable solver returns a matching with at least as many edges as any other matching.” Its source, as the card gives it: “Section 3 (Correctness of the Lean Solver) of the accompanying paper.”

## Project

- Authors: Ziyang Jin.
- Source: *Verified Blocking Phases for Maximum Matching in Lean 4*, [https://aixiv.online/abs/2611.02026](https://aixiv.online/abs/2611.02026).
- Project repository: [ziyang-theory/maximum_matching](https://github.com/ziyang-theory/maximum_matching), at commit [c1cc4263](https://github.com/ziyang-theory/maximum_matching/tree/c1cc42635aaec7a53f2479a8c2f095491432fd36).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C70, 68R10.
- In Lean Pool: [LeanPool/MaximumMatching](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MaximumMatching), from the card [LeanPool/projects/maximum-matching.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/maximum-matching.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/maximum-matching.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/maximum-matching.yaml)
- [Lean Pool at 96955412: LeanPool/MaximumMatching](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MaximumMatching)
