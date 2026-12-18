---
declaration: theorem
origin: cited
lean: AME7.ame_7_exists_iff, AME72.ame_7_2_not_exists, AME72.PauliRoute.ame_7_2_not_exists
statement: formalized
proof: formalized
---

# Absolutely maximally entangled states of seven parties

> Classifies seven-party absolutely maximally entangled pure states in local dimension at least two. At every local dimension at least three it constructs a pure state whose three-party reductions are maximally mixed. It gives two proofs of nonexistence for seven qubits, by state inversion and by the parity of products of Pauli strings.

*Quoted from the card [LeanPool/projects/ame-seven.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ame-seven.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`AME7.ame_7_exists_iff`](https://leanpool.github.io/lean-pool/LeanPool/AMESeven/FormalTarget.html#AME7.ame_7_exists_iff) (theorem; a main declaration), declared in [LeanPool/AMESeven/FormalTarget.lean, line 56](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AMESeven/FormalTarget.lean#L56): “For local dimension d at least two, an AME(7, d) pure state exists exactly when d is at least three.” Its source, as the card gives it: “Shi, Zhang, Zhao and Li, arXiv:2608.01011, Theorem 1, Eqs. (2) to (39) and Tables I to III. Blore uses circulant witnesses for dimensions four and eight.”
- [`AME72.ame_7_2_not_exists`](https://leanpool.github.io/lean-pool/LeanPool/AMESeven/Qubits/FormalTarget.html#AME72.ame_7_2_not_exists) (theorem; a main declaration), declared in [LeanPool/AMESeven/Qubits/FormalTarget.lean, line 58](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AMESeven/Qubits/FormalTarget.lean#L58): “No pure state of seven qubits has every three-qubit reduction maximally mixed.” Its source, as the card gives it: “Huber, Gühne and Siewert, arXiv:1608.06228, Eqs. (7) and (9) and Observation 2, give the specialized reduction relations and seven-qubit nonexistence. The Lean proof uses the state inversion and the complementary eigenvector relation from Wyderka, Huber and Gühne, arXiv:1710.00758, Eqs. (5), (9) and (10).”
- [`AME72.PauliRoute.ame_7_2_not_exists`](https://leanpool.github.io/lean-pool/LeanPool/AMESeven/Qubits/PauliRoute.html#AME72.PauliRoute.ame_7_2_not_exists) (theorem; a main declaration), declared in [LeanPool/AMESeven/Qubits/PauliRoute.lean, line 178](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AMESeven/Qubits/PauliRoute.lean#L178): “The same seven-qubit nonexistence follows using the commutation parity of Pauli strings.” Its source, as the card gives it: “Huber, Gühne and Siewert, arXiv:1608.06228, Lemma 1, Observation 2 and Eqs. (17) to (21).”

## Project

- Authors: Zayn Blore.
- Source: *Complete Existence Classification of Seven-Partite Absolutely Maximally Entangled States*, [arXiv:2608.01011](https://arxiv.org/abs/2608.01011).
- Project repository: [zblore/fc-ame-7](https://github.com/zblore/fc-ame-7), at commit [974bf30a](https://github.com/zblore/fc-ame-7/tree/974bf30aa49e4bf4b1d8f0be2eb22b9ce02cde42).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P40, 81P45, 05B15.
- In Lean Pool: [LeanPool/AMESeven](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AMESeven), from the card [LeanPool/projects/ame-seven.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ame-seven.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/ame-seven.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ame-seven.yaml)
- [Lean Pool at 8288221d: LeanPool/AMESeven](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/AMESeven)
