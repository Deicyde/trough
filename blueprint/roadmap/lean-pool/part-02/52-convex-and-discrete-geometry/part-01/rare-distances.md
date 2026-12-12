---
declaration: theorem
origin: cited
lean: RareDistances.FC.tendsto_minLowMultiplicityDistances, RareDistances.FC.rare_distances_unbounded, RareDistances.FC.two_rare_distances_eventually
statement: formalized
proof: formalized
---

# The number of rare distances tends to infinity

> Proves the second part of Erdős Problem 132. In a finite set of n points in the Euclidean plane, a distance is rare if it occurs between at least one and at most n unordered pairs. For each K, every sufficiently large set has more than K rare distances. The proof develops bounds for convex layers, circle incidences, and congruence classes of point configurations.

*Quoted from the card [LeanPool/projects/rare-distances.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/rare-distances.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`RareDistances.FC.tendsto_minLowMultiplicityDistances`](https://leanpool.github.io/lean-pool/LeanPool/RareDistances/Erdos132.html#RareDistances.FC.tendsto_minLowMultiplicityDistances) (theorem; a main declaration), declared in [LeanPool/RareDistances/Erdos132.lean, line 83](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RareDistances/Erdos132.lean#L83): “The minimum number of rare distances over all n-point sets tends to infinity with n.”
- [`RareDistances.FC.rare_distances_unbounded`](https://leanpool.github.io/lean-pool/LeanPool/RareDistances/Erdos132.html#RareDistances.FC.rare_distances_unbounded) (theorem; a main declaration), declared in [LeanPool/RareDistances/Erdos132.lean, line 68](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RareDistances/Erdos132.lean#L68): “For every K, every sufficiently large finite set of planar points has more than K rare distances.”
- [`RareDistances.FC.two_rare_distances_eventually`](https://leanpool.github.io/lean-pool/LeanPool/RareDistances/Erdos132.html#RareDistances.FC.two_rare_distances_eventually) (theorem; a main declaration), declared in [LeanPool/RareDistances/Erdos132.lean, line 76](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RareDistances/Erdos132.lean#L76): “Every sufficiently large finite set of planar points has at least two rare distances.”

## Project

- Authors: Dwij Mehta.
- Source: *Erdős Problem 132, second question*, [https://www.erdosproblems.com/132](https://www.erdosproblems.com/132).
- Project repository: [dwijm12/erdos-132](https://github.com/dwijm12/erdos-132), at commit [83ad87b6](https://github.com/dwijm12/erdos-132/tree/83ad87b6d1ca47cb606b9518ca75f7042833d17f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52C10.
- In Lean Pool: [LeanPool/RareDistances](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RareDistances), from the card [LeanPool/projects/rare-distances.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/rare-distances.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/rare-distances.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/rare-distances.yaml)
- [Lean Pool at 96955412: LeanPool/RareDistances](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/RareDistances)
