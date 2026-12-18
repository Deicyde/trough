---
declaration: theorem
origin: cited
lean: Lieb.normImmanant_le_permanent, Lieb.normImmanant_le_permanent_of_ge_10_132, Lieb.exists_normImmanant_le_permanent, Lieb.normImmanant_le_permanent_of_durfeeRank_le_seven, Lieb.normImmanant_le_permanent_of_le_63
statement: formalized
proof: formalized
---

# Lieb’s permanental dominance for immanants

> For a complex Hermitian positive semidefinite matrix of every positive order, each normalized immanant from an irreducible character of the full symmetric group is real and bounded above by the permanent. The proof develops Specht character, tableau, and cycle-sum estimates and checks the finite comparisons in Lean.

*Quoted from the card [LeanPool/projects/lieb-permanental-dominance.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lieb-permanental-dominance.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Lieb.normImmanant_le_permanent`](https://leanpool.github.io/lean-pool/LeanPool/LiebPermanentalDominance/LiebAll/Frozen/Dominance.html#Lieb.normImmanant_le_permanent) (theorem; a main declaration), declared in [LeanPool/LiebPermanentalDominance/LiebAll/Frozen/Dominance.lean, line 22](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance/LiebAll/Frozen/Dominance.lean#L22): “For every complex Hermitian positive semidefinite matrix of positive order and every partition of that order, the normalized immanant and the permanent are both real, and the normalized immanant is at most the permanent.” Its source, as the card gives it: “LiebAll/Frozen/Dominance.lean in the v2.0.0 release”
- [`Lieb.normImmanant_le_permanent_of_ge_10_132`](https://leanpool.github.io/lean-pool/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceLargeOrder.html#Lieb.normImmanant_le_permanent_of_ge_10_132) (theorem; a main declaration), declared in [LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceLargeOrder.lean, line 30](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceLargeOrder.lean#L30): “For every complex Hermitian positive semidefinite matrix of order at least 10^132 and every partition of that order, the normalized immanant is at most the permanent.” Its source, as the card gives it: “Lieb/Frozen/DominanceLargeOrder.lean in the v2.0.0 release”
- [`Lieb.exists_normImmanant_le_permanent`](https://leanpool.github.io/lean-pool/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceEventually.html#Lieb.exists_normImmanant_le_permanent) (theorem; a main declaration), declared in [LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceEventually.lean, line 30](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceEventually.lean#L30): “There is a uniform order threshold such that, at every order at or above it, the normalized immanant is at most the permanent for every complex Hermitian positive semidefinite matrix and every partition of that order.” Its source, as the card gives it: “Lieb/Frozen/DominanceEventually.lean in the v2.0.0 release”
- [`Lieb.normImmanant_le_permanent_of_durfeeRank_le_seven`](https://leanpool.github.io/lean-pool/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceBoundedDurfee.html#Lieb.normImmanant_le_permanent_of_durfeeRank_le_seven) (theorem; a main declaration), declared in [LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceBoundedDurfee.lean, line 31](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceBoundedDurfee.lean#L31): “For every complex Hermitian positive semidefinite matrix and every partition of its order with Durfee rank at most seven, the normalized immanant is at most the permanent.” Its source, as the card gives it: “Lieb/Frozen/DominanceBoundedDurfee.lean in the v2.0.0 release”
- [`Lieb.normImmanant_le_permanent_of_le_63`](https://leanpool.github.io/lean-pool/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceSmallOrder.html#Lieb.normImmanant_le_permanent_of_le_63) (theorem; a main declaration), declared in [LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceSmallOrder.lean, line 30](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance/Lieb/Frozen/DominanceSmallOrder.lean#L30): “For every complex Hermitian positive semidefinite matrix of order at most 63 and every partition of that order, the normalized immanant is at most the permanent.” Its source, as the card gives it: “Lieb/Frozen/DominanceSmallOrder.lean in the v2.0.0 release”

## Project

- Authors: Dmitriy Kunisky.
- Source: *Lieb’s permanental dominance conjecture for immanants*, [paper](https://github.com/tkunisky/lieb-permanental-dominance/blob/24bd5ac59a73b688feaaad632cd51681320f473c/paper/paper-all-orders.pdf).
- Project repository: [tkunisky/lieb-permanental-dominance](https://github.com/tkunisky/lieb-permanental-dominance), at commit [24bd5ac5](https://github.com/tkunisky/lieb-permanental-dominance/tree/24bd5ac59a73b688feaaad632cd51681320f473c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 15A15, 20C30, 05E10.
- In Lean Pool: [LeanPool/LiebPermanentalDominance](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance), from the card [LeanPool/projects/lieb-permanental-dominance.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lieb-permanental-dominance.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/lieb-permanental-dominance.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lieb-permanental-dominance.yaml)
- [Lean Pool at 8288221d: LeanPool/LiebPermanentalDominance](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LiebPermanentalDominance)
