---
declaration: theorem
origin: cited
lean: SlotTree.main_explicit, SlotTree.exact_transfer_real, SlotTree.half_integral, SlotTree.bit_complexity, SlotTree.skiving, SlotTree.exact_volume, SlotTree.exact_volume_skiving
statement: formalized
proof: formalized
---

# Slot trees and additive configuration LP gaps

> Constructs distinct rational bin-packing instances at every sufficiently large size with both configuration LP optima equal to one third of the item count. Slot-tree matchings give the exact integer optimum of the constructed family and a normalized additive gap tending to 1/4. The development also covers half-integral matchings, binary encodings, and exact-volume packing and skiving.

*Quoted from the card [LeanPool/projects/slot-trees.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/slot-trees.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SlotTree.main_explicit`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/Main.html#SlotTree.main_explicit) (theorem; a main declaration), declared in [LeanPool/SlotTrees/Main.lean, line 70](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/Main.lean#L70): “At every sufficiently large item count n, there are n distinct rational sizes in (1/4, 1/2) with LP optima n/3 in the bin-packing and cutting-stock models. The explicit integer optimum minus n/3, divided by √(log n / log log n), tends to 1/4.” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, Theorem 1 and the explicit witness for the integer optimum.”
- [`SlotTree.exact_transfer_real`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/Transfer.html#SlotTree.exact_transfer_real) (theorem; a main declaration), declared in [LeanPool/SlotTrees/Transfer.lean, line 161](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/Transfer.lean#L161): “A fractional perfect matching of legal triples on three real lists of length k with integral matching deficiency q yields 3k rational item sizes arbitrarily near 1/3, LP optima k, and packing optimum k + ⌈q/8⌉.” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, Theorem 5, exact transfer.”
- [`SlotTree.half_integral`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/HalfIntegral.html#SlotTree.half_integral) (theorem; a main declaration), declared in [LeanPool/SlotTrees/HalfIntegral.lean, line 257](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/HalfIntegral.lean#L257): “Both LP optima of the unpadded family are attained by indexed rows of weight 1/2. Different rows may represent the same configuration. The normalized gap tends to 1/8.” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, Proposition 6, half-integral family.”
- [`SlotTree.bit_complexity`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/Encoding.html#SlotTree.bit_complexity) (theorem; a main declaration), declared in [LeanPool/SlotTrees/Encoding.lean, line 106](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/Encoding.lean#L106): “The main family admits a fixed-width encoding of length (n+1)(3n+8) bits, at most 8n² for sufficiently large n.” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, section 5.4, binary encoding.”
- [`SlotTree.skiving`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/Skiving.html#SlotTree.skiving) (theorem; a main declaration), declared in [LeanPool/SlotTrees/Skiving.lean, line 369](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/Skiving.lean#L369): “For every sufficiently large n, the reflected construction gives skiving-stock instances with LP value n/3 in both models and a normalized gap tending to 1/8.” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, Section 7, Corollary 10.”
- [`SlotTree.exact_volume`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/Volume.html#SlotTree.exact_volume) (theorem; a main declaration), declared in [LeanPool/SlotTrees/Volume.lean, line 132](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/Volume.lean#L132): “For every positive δ and every sufficiently large size 3m, the exact-volume construction gives total volume and LP optima m with packing gap at least (1/8 − δ) times √(log (3m) / log log (3m)).” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, Corollary 8, exact-volume packing bound.”
- [`SlotTree.exact_volume_skiving`](https://leanpool.github.io/lean-pool/LeanPool/SlotTrees/Combined.html#SlotTree.exact_volume_skiving) (theorem; a main declaration), declared in [LeanPool/SlotTrees/Combined.lean, line 76](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees/Combined.lean#L76): “The exact-volume packing and reflected skiving instances can be chosen together, with their normalized gaps bounded below by 1/8 − δ and 1/16 − δ, respectively.” Its source, as the card gives it: “Ripatti, arXiv:2612.24601v1, Corollary 10 and the joint theorem in “Formal verification in Lean 4” (https://arxiv.org/html/2612.24601v1\#Sx2).”

## Project

- Authors: Artem Ripatti.
- Source: *Slot trees and the additive configuration gap in bin packing* by Artem Ripatti, [arXiv:2612.24601v1](https://arxiv.org/abs/2612.24601v1).
- Project repository: [aripatti/slot-trees](https://github.com/aripatti/slot-trees), at commit [c6ed3cae](https://github.com/aripatti/slot-trees/tree/c6ed3caefadd7e440031985022c5c1958c379a03).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 90C27, 05C65.
- In Lean Pool: [LeanPool/SlotTrees](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees), from the card [LeanPool/projects/slot-trees.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/slot-trees.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/slot-trees.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/slot-trees.yaml)
- [Lean Pool at 8288221d: LeanPool/SlotTrees](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SlotTrees)
