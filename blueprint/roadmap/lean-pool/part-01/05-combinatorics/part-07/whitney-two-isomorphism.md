---
declaration: theorem
origin: cited
lean: Theorie.Reseaux.whitney_twoIsomorphism_theorem, Theorie.Reseaux.whitney_threeConnected_unilateral_specialization
statement: formalized
proof: formalized
---

# Whitney's two-isomorphism theorem for graphic matroids

> Finite indexed networks without isolated vertices have the same graphic matroid under a prescribed edge correspondence exactly when they are Whitney two-isomorphic. The development builds graphic matroids in Mathlib's matroid API and studies graph blocks, circuits and cocircuits, separations, and Whitney transformations. For two networks with finite vertex and edge types, it also reconstructs a loopless three-connected source from its graphic matroid when the target has no isolated vertices.

*Quoted from the card [LeanPool/projects/whitney-two-isomorphism.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/whitney-two-isomorphism.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Theorie.Reseaux.whitney_twoIsomorphism_theorem`](https://leanpool.github.io/lean-pool/LeanPool/WhitneyTwoIsomorphism/Matroides/WhitneyTheorem.html#Theorie.Reseaux.whitney_twoIsomorphism_theorem) (theorem; a main declaration), declared in [LeanPool/WhitneyTwoIsomorphism/Matroides/WhitneyTheorem.lean, line 34](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhitneyTwoIsomorphism/Matroides/WhitneyTheorem.lean#L34): “An edge bijection between finite networks without isolated vertices identifies their graphic matroids exactly when it is realized by Whitney two-isomorphism.” Its source, as the card gives it: “James Oxley, Matroid Theory, second edition (2011), Theorem 5.3.1, p. 146, with the edge correspondence fixed as in the proof on p. 149.”
- [`Theorie.Reseaux.whitney_threeConnected_unilateral_specialization`](https://leanpool.github.io/lean-pool/LeanPool/WhitneyTwoIsomorphism/Matroides/GraphicMatroidReconstruction.html#Theorie.Reseaux.whitney_threeConnected_unilateral_specialization) (theorem; a main declaration), declared in [LeanPool/WhitneyTwoIsomorphism/Matroides/GraphicMatroidReconstruction.lean, line 790](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhitneyTwoIsomorphism/Matroides/GraphicMatroidReconstruction.lean#L790): “For two indexed networks with finite vertex and edge types, if the source is loopless with three-connected simple support and the target has no isolated vertices, graphic matroid equivalence is equivalent to unoriented graphical isomorphism inducing the prescribed edge bijection.” Its source, as the card gives it: “The upstream graphic-matroid reconstruction theorem, a unilateral form of Oxley, Lemma 5.3.2, p. 146.”

## Project

- Authors: Sébastien Sergenton.
- Source: *Théorie, graphic matroids and Whitney two-isomorphism* by Sébastien Sergenton.
- Project repository: [s-sergenton-boop/Theorie](https://github.com/s-sergenton-boop/Theorie), at commit [db42eb07](https://github.com/s-sergenton-boop/Theorie/tree/db42eb07057354511734f0c5d3506e827d9e0de9).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05B35, 05C40.
- In Lean Pool: [LeanPool/WhitneyTwoIsomorphism](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhitneyTwoIsomorphism), from the card [LeanPool/projects/whitney-two-isomorphism.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/whitney-two-isomorphism.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/whitney-two-isomorphism.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/whitney-two-isomorphism.yaml)
- [Lean Pool at e17b2049: LeanPool/WhitneyTwoIsomorphism](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhitneyTwoIsomorphism)
