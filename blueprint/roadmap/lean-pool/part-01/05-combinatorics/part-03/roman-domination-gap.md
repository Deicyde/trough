---
declaration: theorem
origin: cited
lean: Roman.chen_gap, Roman.chen_one_below, Roman.partition_equality, Roman.degree_matching
statement: formalized
proof: formalized
---

# The first gap in Chen’s Roman domination bound

> An edge joining distinct degree classes forces the sum of the Roman domination numbers of a finite graph and its degree complement to fall at least two below Chen’s bound. The project characterizes deficit one by within-class packing conditions. It also proves a partition version of the equality criterion and lower bounds on deficit from matchings of degree classes.

*Quoted from the card [LeanPool/projects/roman-domination-gap.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/roman-domination-gap.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Roman.chen_gap`](https://leanpool.github.io/lean-pool/LeanPool/RomanDominationGap/Bounds.html#Roman.chen_gap) (theorem; a main declaration), declared in [LeanPool/RomanDominationGap/Bounds.lean, line 1211](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RomanDominationGap/Bounds.lean#L1211): “An edge between distinct original degree classes forces deficit at least two in Chen’s Roman domination bound.” Its source, as the card gives it: “Upstream note, Theorem A. The underlying bound is Chen, Mathematics 14(11), 1797, Theorem 3.”
- [`Roman.chen_one_below`](https://leanpool.github.io/lean-pool/LeanPool/RomanDominationGap/Bounds.html#Roman.chen_one_below) (theorem; a main declaration), declared in [LeanPool/RomanDominationGap/Bounds.lean, line 1892](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RomanDominationGap/Bounds.lean#L1892): “Deficit one occurs exactly when the degree classes are separated and exactly one satisfies the exceptional packing criterion while all others are tight.” Its source, as the card gives it: “Upstream note, Theorem B, in its packing formulation.”
- [`Roman.partition_equality`](https://leanpool.github.io/lean-pool/LeanPool/RomanDominationGap/Bounds.html#Roman.partition_equality) (theorem; a main declaration), declared in [LeanPool/RomanDominationGap/Bounds.lean, line 1325](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RomanDominationGap/Bounds.lean#L1325): “For any disjoint family of vertex sets flipped internally, equality holds exactly when all blocks meet the local equality condition and the cross-block edges are confined to a matching on singleton blocks.” Its source, as the card gives it: “Upstream note, Theorem C. The degree-class equality case credits the earlier public equality argument.”
- [`Roman.degree_matching`](https://leanpool.github.io/lean-pool/LeanPool/RomanDominationGap/Bounds.html#Roman.degree_matching) (theorem; a main declaration), declared in [LeanPool/RomanDominationGap/Bounds.lean, line 2132](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RomanDominationGap/Bounds.lean#L2132): “A matching of degree classes joined by crossing edges gives a deficit of at least its size, at least twice the number of pairs meeting a large class, and at least twice the number of other pairs minus one.” Its source, as the card gives it: “Upstream note, Theorem D. A large class has size at least three.”

## Project

- Authors: Fierthraix.
- Source: *The first gap in Chen’s Roman domination bound*.
- Project repository: [Fierthraix/roman-domination-gap](https://github.com/Fierthraix/roman-domination-gap), at commit [a2f50bb4](https://github.com/Fierthraix/roman-domination-gap/tree/a2f50bb49fa74532a0a67c141aeaf8f7899abbd1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C69, 05C35.
- In Lean Pool: [LeanPool/RomanDominationGap](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RomanDominationGap), from the card [LeanPool/projects/roman-domination-gap.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/roman-domination-gap.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/roman-domination-gap.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/roman-domination-gap.yaml)
- [Lean Pool at e17b2049: LeanPool/RomanDominationGap](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/RomanDominationGap)
