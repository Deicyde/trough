---
declaration: theorem
origin: cited
lean: SolovayKitaev.solovay_kitaev, SolovayKitaev.exponent_mem_Ioo
statement: formalized
proof: formalized
---

# Solovay–Kitaev approximation by Clifford+T words

> Proves the single-qubit Solovay–Kitaev bound in the operator norm. Every matrix in SU(2) is approximated directly by words in H, T and the inverse of T, with length bounded by a constant times log(1/ε) to the Dawson–Nielsen exponent. The development constructs rotation circles in the closure of Clifford+T words, derives finite nets, and proves commutator perturbation bounds and the recursive gate count.

*Quoted from the card [LeanPool/projects/solovay-kitaev.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/solovay-kitaev.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SolovayKitaev.solovay_kitaev`](https://leanpool.github.io/lean-pool/LeanPool/SolovayKitaev/Basic.html#SolovayKitaev.solovay_kitaev) (theorem; a main declaration), declared in [LeanPool/SolovayKitaev/Basic.lean, line 37](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SolovayKitaev/Basic.lean#L37): “There are positive constants K and e such that for every 0 < ε ≤ e, every SU(2) matrix is within ε in the operator norm of the value of an H, T, T⁻¹ word of length at most K times log(1/ε) to the power log(5)/log(3/2).” Its source, as the card gives it: “Zayn Blore, solovay_kitaev in the pinned Basic.lean. The proof adapts Dawson and Nielsen’s recursion in Sections 3 and 4 using a determinant-gap argument for the original H, T and T⁻¹ gates.”
- [`SolovayKitaev.exponent_mem_Ioo`](https://leanpool.github.io/lean-pool/LeanPool/SolovayKitaev/Basic.html#SolovayKitaev.exponent_mem_Ioo) (theorem; a main declaration), declared in [LeanPool/SolovayKitaev/Basic.lean, line 45](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SolovayKitaev/Basic.lean#L45): “The exponent log(5)/log(3/2) is strictly between 3 and 4.” Its source, as the card gives it: “Zayn Blore, exponent_mem_Ioo in the pinned Basic.lean, for the exponent from Dawson and Nielsen’s recursion bound.”

## Project

- Authors: Zayn Blore.
- Source: *The Solovay–Kitaev theorem for Clifford+T words*, [https://github.com/zblore/solovay-kitaev-lean/blob/4579418fe09fefdfee33f54e018c854e14ff86fb/SolovayKitaevLean/Basic.lean](https://github.com/zblore/solovay-kitaev-lean/blob/4579418fe09fefdfee33f54e018c854e14ff86fb/SolovayKitaevLean/Basic.lean).
- Project repository: [zblore/solovay-kitaev-lean](https://github.com/zblore/solovay-kitaev-lean), at commit [4579418f](https://github.com/zblore/solovay-kitaev-lean/tree/4579418fe09fefdfee33f54e018c854e14ff86fb).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P68, 68Q12, 81P65.
- In Lean Pool: [LeanPool/SolovayKitaev](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SolovayKitaev), from the card [LeanPool/projects/solovay-kitaev.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/solovay-kitaev.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/solovay-kitaev.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/solovay-kitaev.yaml)
- [Lean Pool at 8288221d: LeanPool/SolovayKitaev](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/SolovayKitaev)
