---
declaration: theorem
origin: cited
lean: Heilbronn.Nine.optimal_value, Heilbronn.Nine.heilbronn_number, Heilbronn.Nine.optimal_configurations
statement: formalized
proof: formalized
---

# The Heilbronn triangle problem for nine points in the unit square

> Proves that the largest possible least triangle area among nine points in the closed unit square is (9√65 − 55)/320 and classifies the configurations attaining it up to square symmetry and relabeling. The proof uses feasible shears to reduce maximizers to five geometric families and verifies polynomial exclusion certificates with a kernel-checked cover tree.

*Quoted from the card [LeanPool/projects/heilbronn-nine.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/heilbronn-nine.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Heilbronn.Nine.optimal_value`](https://leanpool.github.io/lean-pool/LeanPool/Heilbronn/Nine/Uniqueness.html#Heilbronn.Nine.optimal_value) (theorem; a main declaration), declared in [LeanPool/Heilbronn/Nine/Uniqueness.lean, line 92](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Heilbronn/Nine/Uniqueness.lean#L92): “The least triangle areas of nine-point configurations have a greatest element, (9√65 − 55)/320.” Its source, as the card gives it: “Upstream nine-point proof, Heilbronn/Nine/Uniqueness.lean. Comellas and Yebra's construction appears in Section 3 of doi:10.37236/1623.”
- [`Heilbronn.Nine.heilbronn_number`](https://leanpool.github.io/lean-pool/LeanPool/Heilbronn/Nine/Uniqueness.html#Heilbronn.Nine.heilbronn_number) (theorem; a main declaration), declared in [LeanPool/Heilbronn/Nine/Uniqueness.lean, line 96](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Heilbronn/Nine/Uniqueness.lean#L96): “The Heilbronn number of the square for nine points is (9√65 − 55)/320.”
- [`Heilbronn.Nine.optimal_configurations`](https://leanpool.github.io/lean-pool/LeanPool/Heilbronn/Nine/Uniqueness.html#Heilbronn.Nine.optimal_configurations) (theorem; a main declaration), declared in [LeanPool/Heilbronn/Nine/Uniqueness.lean, line 101](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Heilbronn/Nine/Uniqueness.lean#L101): “A configuration in the closed unit square attains the optimum if and only if it is the Comellas–Yebra configuration up to a square symmetry and a permutation of the points.”

## Project

- Authors: The-Anh Vu-Le.
- Source: *Heilbronn n=9, complete exact proof and equality classification*.
- Project repository: [vltanh/lean4-heilbronn](https://github.com/vltanh/lean4-heilbronn), at commit [a405d9b7](https://github.com/vltanh/lean4-heilbronn/tree/a405d9b79c16eb34dc1c199b765d69231c7d17cf).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “The-Anh Vu-Le directed the development. Upstream credits ChatGPT 6 Pro with the draft proof and Claude Opus 5.5 with the Lean formalization.”
- License: Apache-2.0.
- MSC2020: 52C10, 52A40.
- In Lean Pool: [LeanPool/Heilbronn](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Heilbronn), from the card [LeanPool/projects/heilbronn-nine.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/heilbronn-nine.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/heilbronn-nine.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/heilbronn-nine.yaml)
- [Lean Pool at 8288221d: LeanPool/Heilbronn](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Heilbronn)
