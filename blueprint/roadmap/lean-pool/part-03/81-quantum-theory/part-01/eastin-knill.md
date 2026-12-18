---
declaration: theorem
origin: cited
lean: EastinKnill.isLogical_iff, EastinKnill.finitely_many_logical_gates, EastinKnill.eastin_knill, EastinKnill.eastin_knill_transversal
statement: formalized
proof: formalized
---

# The Eastin–Knill theorem for transversal quantum gates

> Proves finiteness up to scalar of the logical transversal operations of a finite quantum code that detects every single-site error. If the code has dimension at least two, a logical unitary stays a positive distance from every transversal logical operation even after arbitrary rescaling. The scalar-action subgroup is open in the compact group of logical transversal gates. The argument also applies to transversal gates across several code blocks.

*Quoted from the card [LeanPool/projects/eastin-knill.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/eastin-knill.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`EastinKnill.isLogical_iff`](https://leanpool.github.io/lean-pool/LeanPool/EastinKnill/Logical.html#EastinKnill.isLogical_iff) (theorem; a main declaration), declared in [LeanPool/EastinKnill/Logical.lean, line 33](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/EastinKnill/Logical.lean#L33): “A product of single-site unitaries commutes with the code projector if and only if it preserves its image.” Its source, as the card gives it: “Eastin and Knill (2009), Equation (1) and Lemma 1.”
- [`EastinKnill.finitely_many_logical_gates`](https://leanpool.github.io/lean-pool/LeanPool/EastinKnill/Finite.html#EastinKnill.finitely_many_logical_gates) (theorem; a main declaration), declared in [LeanPool/EastinKnill/Finite.lean, line 76](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/EastinKnill/Finite.lean#L76): “If a code detects every single-site error, logical transversal gates have only finitely many actions on the code up to scalar.” Its source, as the card gives it: “Eastin and Knill (2009), Theorem 1 and its proof. Blore's Lean formulation makes scalar freedom explicit.”
- [`EastinKnill.eastin_knill`](https://leanpool.github.io/lean-pool/LeanPool/EastinKnill/NotUniversal.html#EastinKnill.eastin_knill) (theorem; a main declaration), declared in [LeanPool/EastinKnill/NotUniversal.lean, line 131](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/EastinKnill/NotUniversal.lean#L131): “For a code of rank at least two detecting every single-site error, some logical unitary is at uniformly positive entrywise distance on the code from every rescaled logical transversal gate.” Its source, as the card gives it: “Eastin and Knill (2009), Theorem 1 for non-universality. The uniform entrywise gap over arbitrary complex rescalings is Blore's Lean formulation of that conclusion.”
- [`EastinKnill.eastin_knill_transversal`](https://leanpool.github.io/lean-pool/LeanPool/EastinKnill/Blocks.html#EastinKnill.eastin_knill_transversal) (theorem; a main declaration), declared in [LeanPool/EastinKnill/Blocks.lean, line 133](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/EastinKnill/Blocks.lean#L133): “Gates transversal across code blocks that detect all single-site errors have finitely many logical actions up to scalar for any combined code rank. If the combined rank is at least two, the uniform entrywise separation conclusion also holds.” Its source, as the card gives it: “Eastin and Knill (2009), Corollary 1 for non-universality. Blore's Lean formulation applies the phase-corrected finiteness argument to the transversal parts without a rank hypothesis and gives the uniform entrywise gap on the combined code.”

## Project

- Authors: Zayn Blore.
- Source: *Restrictions on Transversal Encoded Quantum Gate Sets*, [doi:10.1103/PhysRevLett.102.110502](https://doi.org/10.1103/PhysRevLett.102.110502), [arXiv:0811.4262](https://arxiv.org/abs/0811.4262).
- Project repository: [zblore/eastin-knill-lean](https://github.com/zblore/eastin-knill-lean), at commit [bbdd876e](https://github.com/zblore/eastin-knill-lean/tree/bbdd876e794a6137ae2fdcc35cf4d88a15dd346a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P73, 81P68.
- In Lean Pool: [LeanPool/EastinKnill](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/EastinKnill), from the card [LeanPool/projects/eastin-knill.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/eastin-knill.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/eastin-knill.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/eastin-knill.yaml)
- [Lean Pool at 8288221d: LeanPool/EastinKnill](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/EastinKnill)
