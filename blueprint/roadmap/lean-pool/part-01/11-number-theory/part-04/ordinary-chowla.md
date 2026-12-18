---
declaration: theorem
origin: cited
lean: OrdinaryChowla.shifts, OrdinaryChowla.patternsInProgression, OrdinaryChowla.affineRealCutoff, OrdinaryChowla.localCriterionReal, OrdinaryChowla.localUniformityReal
statement: formalized
proof: formalized
---

# Ordinary Chowla correlations of all orders

> For every fixed nonempty finite set of distinct nonnegative shifts, the ordinary average of the corresponding product of Liouville values tends to zero through all integer cutoffs. Every sign pattern on k distinct integer shifts has relative density 2^(-k) in each fixed arithmetic progression. The affine theorem allows real cutoffs, periodic weights and mixed Liouville and Möbius products. The proof also gives a local Gowers uniformity criterion and decay at every growing length up to the starting scale. The proof uses Lean Pool’s theorem on Dirichlet L-functions.

*Quoted from the card [LeanPool/projects/ordinary-chowla.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ordinary-chowla.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OrdinaryChowla.shifts`](https://leanpool.github.io/lean-pool/LeanPool/OrdinaryChowla/Main.html#OrdinaryChowla.shifts) (theorem; a main declaration), declared in [LeanPool/OrdinaryChowla/Main.lean, line 41](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla/Main.lean#L41): “For every nonempty finite set S of natural numbers, the average over 1 ≤ n ≤ N of the product of λ(n+h) over h in S tends to zero as N tends to infinity.”
- [`OrdinaryChowla.patternsInProgression`](https://leanpool.github.io/lean-pool/LeanPool/OrdinaryChowla/Main.html#OrdinaryChowla.patternsInProgression) (theorem; a main declaration), declared in [LeanPool/OrdinaryChowla/Main.lean, line 80](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla/Main.lean#L80): “Fix k distinct integer shifts and assign a sign to each. Among positive integers n ≤ x in any fixed residue class modulo d > 0, the proportion for which all k shifted Liouville values have the assigned signs tends to 2^(-k).”
- [`OrdinaryChowla.affineRealCutoff`](https://leanpool.github.io/lean-pool/LeanPool/OrdinaryChowla/Main.html#OrdinaryChowla.affineRealCutoff) (theorem; a main declaration), declared in [LeanPool/OrdinaryChowla/Main.lean, line 111](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla/Main.lean#L111): “Take k ≥ 1 fixed integral affine forms of positive slope with pairwise distinct rational roots. For each form choose its Liouville value or a positive odd power of its Möbius value. Multiply by a fixed periodic complex weight and any finite product of positive even Möbius powers on further integral forms of positive slope. The sum over 1 ≤ n ≤ x is o(x) as the real cutoff x tends to infinity. Nonpositive arguments contribute zero.”
- [`OrdinaryChowla.localCriterionReal`](https://leanpool.github.io/lean-pool/LeanPool/OrdinaryChowla/Main.html#OrdinaryChowla.localCriterionReal) (theorem; a main declaration), declared in [LeanPool/OrdinaryChowla/Main.lean, line 143](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla/Main.lean#L143): “Ordinary cancellation at all orders for signed integer shifts is equivalent to vanishing of the mean interval Gowers norms of each order s ≥ 2. For every tolerance, all sufficiently large lengths H work for all sufficiently large real starting scales x depending on H. The sum over integers x ≤ n < 2x is normalized by x.”
- [`OrdinaryChowla.localUniformityReal`](https://leanpool.github.io/lean-pool/LeanPool/OrdinaryChowla/Main.html#OrdinaryChowla.localUniformityReal) (theorem; a main declaration), declared in [LeanPool/OrdinaryChowla/Main.lean, line 167](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla/Main.lean#L167): “For every fixed order s ≥ 2 and every integer length H(x) tending to infinity with H(x) ≤ x eventually, the sum of the interval Gowers norms over integers x ≤ n < 2x divided by x tends to zero as the real scale x tends to infinity.”

## Project

- Authors: Vlado Vojdanovski.
- Source: [paper](https://github.com/Vlado-V/ordinary-chowla/blob/843dda52c32d74b2e6d7ad7901c478af935a7d9c/paper/chowla.pdf).
- Project repository: [Vlado-V/ordinary-chowla](https://github.com/Vlado-V/ordinary-chowla), at commit [843dda52](https://github.com/Vlado-V/ordinary-chowla/tree/843dda52c32d74b2e6d7ad7901c478af935a7d9c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11N37, 11N32, 11B30.
- In Lean Pool: [LeanPool/OrdinaryChowla](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla), from the card [LeanPool/projects/ordinary-chowla.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ordinary-chowla.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/ordinary-chowla.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/ordinary-chowla.yaml)
- [Lean Pool at 8288221d: LeanPool/OrdinaryChowla](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/OrdinaryChowla)
