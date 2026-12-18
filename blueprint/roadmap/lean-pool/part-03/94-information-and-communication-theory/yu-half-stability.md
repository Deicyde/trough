---
declaration: theorem
origin: cited
lean: YuHalf.yuHalfFullBounded, YuHalf.yuHalfFullBoundedEq
statement: formalized
proof: formalized
---

# The symmetric one-half stability conjecture on the Boolean cube

> Proves Yu's symmetric q-stability inequality at q = 1/2 for every balanced bounded function on a finite Boolean cube and every correlation in [-1, 1]. At 0 < |ρ| < 1 the signed coordinate functions are exactly the equality cases. The proof develops noise-operator identities, analytic profile bounds and soundness theorems for kernel-checked interval and branch-and-bound certificates.

*Quoted from the card [LeanPool/projects/yu-half-stability.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/yu-half-stability.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`YuHalf.yuHalfFullBounded`](https://leanpool.github.io/lean-pool/LeanPool/YuHalfStability/YuHalf/Headline.html#YuHalf.yuHalfFullBounded) (theorem; a main declaration), declared in [LeanPool/YuHalfStability/YuHalf/Headline.lean, line 95](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/YuHalfStability/YuHalf/Headline.lean#L95): “If f maps a finite Boolean cube to [-1, 1], has mean zero, and |ρ| ≤ 1, the mean of D applied to the ρ-noise average of f is at least D(|ρ|), where D(t) = √(1 + √(1 - t²)).” Its source, as the card gives it: “Theorem 1.2 at q = 1/2 and Appendix L.1 of arXiv:2612.11578v1.”
- [`YuHalf.yuHalfFullBoundedEq`](https://leanpool.github.io/lean-pool/LeanPool/YuHalfStability/YuHalf/Headline.html#YuHalf.yuHalfFullBoundedEq) (theorem; a main declaration), declared in [LeanPool/YuHalfStability/YuHalf/Headline.lean, line 100](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/YuHalfStability/YuHalf/Headline.lean#L100): “Under the same hypotheses with 0 < |ρ| < 1, equality holds exactly when f is a coordinate projection with either sign.” Its source, as the card gives it: “Theorem 1.2 at q = 1/2 and Appendix L.1 of arXiv:2612.11578v1.”

## Project

- Authors: Adel Javanmard, Vahab Mirrokni, David P. Woodruff.
- Source: *A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2, 9]*, [arXiv:2612.11578](https://arxiv.org/abs/2612.11578), [https://arxiv.org/abs/2612.11578v1](https://arxiv.org/abs/2612.11578v1).
- Project repository: [google-research/symmetric-q-stability-lean](https://github.com/google-research/symmetric-q-stability-lean), at commit [d891d0d7](https://github.com/google-research/symmetric-q-stability-lean/tree/d891d0d792fccc54fb9d4cd7a61ac6756678141d).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 94A15, 60E15, 42C10.
- In Lean Pool: [LeanPool/YuHalfStability](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/YuHalfStability), from the card [LeanPool/projects/yu-half-stability.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/yu-half-stability.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/yu-half-stability.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/yu-half-stability.yaml)
- [Lean Pool at 8288221d: LeanPool/YuHalfStability](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/YuHalfStability)
