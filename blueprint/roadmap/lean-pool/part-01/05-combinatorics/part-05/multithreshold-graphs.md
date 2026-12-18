---
declaration: theorem
origin: cited
lean: MultithresholdGraphs.thresholdNumber_spec, MultithresholdGraphs.thresholdDim_spec, MultithresholdGraphs.classCt_ne_of_ne, MultithresholdGraphs.puleo_open_question_2_true, MultithresholdGraphs.puleo_open_question_3_false, MultithresholdGraphs.puleo_open_question_4_false
statement: formalized
proof: formalized
---

# Three open questions on multithreshold graphs

> Shows that the finite simple graph classes with thresholds −1, 1, and t are pairwise distinct for real t > 1 and form an uncountable family. It also proves that threshold number is unbounded among graphs whose complements have threshold dimension two, and constructs representations and covers attaining the two graph invariants.

*Quoted from the card [LeanPool/projects/multithreshold-graphs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/multithreshold-graphs.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MultithresholdGraphs.thresholdNumber_spec`](https://leanpool.github.io/lean-pool/LeanPool/MultithresholdGraphs/ThresholdDimension.html#MultithresholdGraphs.thresholdNumber_spec) (theorem; a main declaration), declared in [LeanPool/MultithresholdGraphs/ThresholdDimension.lean, line 323](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs/ThresholdDimension.lean#L323): “Every finite simple graph has a multithreshold representation with its minimum threshold number.” Its source, as the card gives it: “Le’s registered BoundednessOQ4, thresholdNumber_spec. Puleo defines threshold number in Section 1.”
- [`MultithresholdGraphs.thresholdDim_spec`](https://leanpool.github.io/lean-pool/LeanPool/MultithresholdGraphs/ThresholdDimension.html#MultithresholdGraphs.thresholdDim_spec) (theorem; a main declaration), declared in [LeanPool/MultithresholdGraphs/ThresholdDimension.lean, line 379](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs/ThresholdDimension.lean#L379): “Every finite simple graph has a threshold cover with its minimum threshold dimension.” Its source, as the card gives it: “Le’s registered BoundednessOQ4, thresholdDim_spec. Puleo defines threshold dimension in Section 1.”
- [`MultithresholdGraphs.classCt_ne_of_ne`](https://leanpool.github.io/lean-pool/LeanPool/MultithresholdGraphs/Results.html#MultithresholdGraphs.classCt_ne_of_ne) (theorem; a main declaration), declared in [LeanPool/MultithresholdGraphs/Results.lean, line 27](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs/Results.lean#L27): “Distinct real parameters above one define distinct classes of finite simple graphs.” Its source, as the card gives it: “The pairwise-distinctness statement of Theorem 1 on page 1 of Le’s registered note. This resolves Puleo’s Open Question 3 in Section 4.”
- [`MultithresholdGraphs.puleo_open_question_2_true`](https://leanpool.github.io/lean-pool/LeanPool/MultithresholdGraphs/Results.html#MultithresholdGraphs.puleo_open_question_2_true) (theorem; a main declaration), declared in [LeanPool/MultithresholdGraphs/Results.lean, line 39](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs/Results.lean#L39): “The classes with real parameter above one are uncountable.” Its source, as the card gives it: “The cardinality consequence of Theorem 1 on page 1 of Le’s registered note. Puleo poses Open Question 2 in Section 4.”
- [`MultithresholdGraphs.puleo_open_question_3_false`](https://leanpool.github.io/lean-pool/LeanPool/MultithresholdGraphs/Results.html#MultithresholdGraphs.puleo_open_question_3_false) (theorem; a main declaration), declared in [LeanPool/MultithresholdGraphs/Results.lean, line 34](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs/Results.lean#L34): “No two distinct parameters above one give the same class.” Its source, as the card gives it: “The pairwise-distinctness statement of Theorem 1 on page 1 of Le’s registered note, answering Puleo’s Open Question 3.”
- [`MultithresholdGraphs.puleo_open_question_4_false`](https://leanpool.github.io/lean-pool/LeanPool/MultithresholdGraphs/ThresholdDimension.html#MultithresholdGraphs.puleo_open_question_4_false) (theorem; a main declaration), declared in [LeanPool/MultithresholdGraphs/ThresholdDimension.lean, line 779](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs/ThresholdDimension.lean#L779): “The threshold number is unbounded when the threshold dimension of the complement is two.” Its source, as the card gives it: “Theorem 2 and its unboundedness consequence on page 2 of Le’s registered note. Puleo poses Open Question 4 in Section 4 (https://arxiv.org/pdf/1905.00099\#page=6).”

## Project

- Authors: Linh V. H. Le.
- Source: *On Three Open Questions of Puleo on Multithreshold Graphs*, [https://github.com/linh-math-proofs/puleo-multithreshold-graphs/blob/7737283b4bc1845418f39ac0412759fcde3ba7fe/NOTE.pdf](https://github.com/linh-math-proofs/puleo-multithreshold-graphs/blob/7737283b4bc1845418f39ac0412759fcde3ba7fe/NOTE.pdf).
- Project repository: [linh-math-proofs/puleo-multithreshold-graphs](https://github.com/linh-math-proofs/puleo-multithreshold-graphs), at commit [7737283b](https://github.com/linh-math-proofs/puleo-multithreshold-graphs/tree/7737283b4bc1845418f39ac0412759fcde3ba7fe).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C62, 05C75.
- In Lean Pool: [LeanPool/MultithresholdGraphs](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs), from the card [LeanPool/projects/multithreshold-graphs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/multithreshold-graphs.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/multithreshold-graphs.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/multithreshold-graphs.yaml)
- [Lean Pool at 8288221d: LeanPool/MultithresholdGraphs](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MultithresholdGraphs)
