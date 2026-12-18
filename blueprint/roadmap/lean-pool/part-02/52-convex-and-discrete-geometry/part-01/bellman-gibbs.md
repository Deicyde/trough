---
declaration: theorem
origin: cited
lean: BellmanForest.bellmanConstant_eq_two, BellmanForest.escapeLength_two
statement: formalized
proof: formalized
---

# Gibbs’ conjecture for Bellman’s lost-in-a-forest problem

> Proves that the least length of a fixed path guaranteed to escape an isosceles triangle with angles 80°, 80°, and 20° and unit base is two. The argument develops a support-point method for Lipschitz paths with unknown initial position and heading, and verifies rational interval certificates for the possible orders of six contacts.

*Quoted from the card [LeanPool/projects/bellman-gibbs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/bellman-gibbs.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BellmanForest.bellmanConstant_eq_two`](https://leanpool.github.io/lean-pool/LeanPool/BellmanForest/Gibbs.html#BellmanForest.bellmanConstant_eq_two) (theorem; a main declaration), declared in [LeanPool/BellmanForest/Gibbs.lean, line 181](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BellmanForest/Gibbs.lean#L181): “For an isosceles triangle of unit base and base angles 80°, the shortest blind escape plan has length exactly two.” Its source, as the card gives it: “Gibbs’ conjecture and its continuous-path proof.”
- [`BellmanForest.escapeLength_two`](https://leanpool.github.io/lean-pool/LeanPool/BellmanForest/Basic.html#BellmanForest.escapeLength_two) (theorem; a main declaration), declared in [LeanPool/BellmanForest/Basic.lean, line 620](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BellmanForest/Basic.lean#L620): “A two-segment path with two unit legs and a 120° turn guarantees escape.” Its source, as the card gives it: “Upper bound from Gibbs’ path.”

## Project

- Authors: Jean-Charles Gouleau.
- Source: *Bellman's lost-in-a-forest problem: a Lean 4 proof of Gibbs' conjecture for the 80-80-20 triangle*, [doi:10.5281/zenodo.25036898](https://doi.org/10.5281/zenodo.25036898).
- Project repository: [specialjcg/bellman-lost-in-forest](https://github.com/specialjcg/bellman-lost-in-forest), at commit [f4798e0b](https://github.com/specialjcg/bellman-lost-in-forest/tree/f4798e0b525985c6daa18ff7d2bce24afdfb82c8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52A10, 49Q10.
- In Lean Pool: [LeanPool/BellmanForest](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BellmanForest), from the card [LeanPool/projects/bellman-gibbs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/bellman-gibbs.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/bellman-gibbs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/bellman-gibbs.yaml)
- [Lean Pool at 8288221d: LeanPool/BellmanForest](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BellmanForest)
