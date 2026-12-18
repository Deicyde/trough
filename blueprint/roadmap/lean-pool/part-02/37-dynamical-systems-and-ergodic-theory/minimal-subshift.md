---
declaration: theorem
origin: cited
lean: MinimalSubshift.exists_non_finitely_generated_minimal_subshift, MinimalSubshift.closure_SV_eq_top, MinimalSubshift.normalClosure_c3_eq_top
statement: formalized
proof: formalized
---

# A minimal subshift of finite type on a non-finitely generated group

> Constructs a countable non-finitely generated group admitting a nontrivial minimal subshift of finite type over a binary alphabet. The proof realizes the Cantor action of Thompson's group V by local constraints and co-induces along a semidirect product. The library includes finite generation of V, normal generation by an explicit three-cycle, and a criterion for minimality in terms of dense orbits.

*Quoted from the card [LeanPool/projects/minimal-subshift.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/minimal-subshift.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MinimalSubshift.exists_non_finitely_generated_minimal_subshift`](https://leanpool.github.io/lean-pool/LeanPool/MinimalSubshift/Construction.html#MinimalSubshift.exists_non_finitely_generated_minimal_subshift) (theorem; a main declaration), declared in [LeanPool/MinimalSubshift/Construction.lean, line 415](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MinimalSubshift/Construction.lean#L415): “Some countable non-finitely generated group admits a nontrivial minimal subshift of finite type over a finite discrete alphabet.” Its source, as the card gives it: “Le, Theorem 1 and its proof in §4. This answers Doucha–Melleray–Tsankov (arXiv:2507.05474v2), Question 7.18(i), and Salo (arXiv:2507.06599), Question 1.”
- [`MinimalSubshift.closure_SV_eq_top`](https://leanpool.github.io/lean-pool/LeanPool/MinimalSubshift/ThompsonVGen.html#MinimalSubshift.closure_SV_eq_top) (theorem; a main declaration), declared in [LeanPool/MinimalSubshift/ThompsonVGen.lean, line 949](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MinimalSubshift/ThompsonVGen.lean#L949): “The six specified prefix substitutions generate Thompson's group V.” Its source, as the card gives it: “Upstream ThompsonVGen.lean, closure_SV_eq_top. Le uses finite generation of V in the proof of Proposition 4(2).”
- [`MinimalSubshift.normalClosure_c3_eq_top`](https://leanpool.github.io/lean-pool/LeanPool/MinimalSubshift/ThompsonVGen.html#MinimalSubshift.normalClosure_c3_eq_top) (theorem; a main declaration), declared in [LeanPool/MinimalSubshift/ThompsonVGen.lean, line 1233](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MinimalSubshift/ThompsonVGen.lean#L1233): “The normal closure in Thompson's group V of the specified three-cycle is all of V.” Its source, as the card gives it: “Upstream ThompsonVGen.lean, normalClosure_c3_eq_top, for the cycle on the prefixes 00000, 00010, and 00001. Le uses simplicity of V for the analogous step with the cycle on 000, 010, and 001 in the proof of Proposition 4(3).”

## Project

- Authors: Linh V. H. Le.
- Source: *A Minimal Subshift of Finite Type on a Non-Finitely Generated Group*, [https://github.com/linh-math-proofs/doucha-melleray-tsankov-2507-05474-q718i/blob/e4ffeebbecd610d84f3148c77d0d26d6992c2384/RESEARCH_NOTE.pdf](https://github.com/linh-math-proofs/doucha-melleray-tsankov-2507-05474-q718i/blob/e4ffeebbecd610d84f3148c77d0d26d6992c2384/RESEARCH_NOTE.pdf).
- Project repository: [linh-math-proofs/doucha-melleray-tsankov-2507-05474-q718i](https://github.com/linh-math-proofs/doucha-melleray-tsankov-2507-05474-q718i), at commit [e4ffeebb](https://github.com/linh-math-proofs/doucha-melleray-tsankov-2507-05474-q718i/tree/e4ffeebbecd610d84f3148c77d0d26d6992c2384).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 37B10, 37B05, 20F65.
- In Lean Pool: [LeanPool/MinimalSubshift](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MinimalSubshift), from the card [LeanPool/projects/minimal-subshift.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/minimal-subshift.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/minimal-subshift.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/minimal-subshift.yaml)
- [Lean Pool at 8288221d: LeanPool/MinimalSubshift](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/MinimalSubshift)
