---
declaration: theorem
origin: cited
lean: GrassmannMinSupport.conjecture_holds, GrassmannMinSupport.nonneg_sum_ge_gaussBinom_mul, GrassmannMinSupport.min_support_d_intersecting
statement: formalized
proof: formalized
---

# Minimum support of low-degree Boolean functions on Grassmann graphs

> Finds the exact minimum size of a nonempty degree-at-most-d family of k-dimensional subspaces over a finite field when 2k ≤ n and d ≤ k. The proof constructs a nonnegative dual certificate from counts of subspaces with prescribed intersection dimensions. It also gives a sharp sum bound for nonnegative real functions and proves that every minimizing Boolean family is d-intersecting.

*Quoted from the card [LeanPool/projects/grassmann-support.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/grassmann-support.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`GrassmannMinSupport.conjecture_holds`](https://leanpool.github.io/lean-pool/LeanPool/GrassmannSupport/MinimumSupport.html#GrassmannMinSupport.conjecture_holds) (theorem; a main declaration), declared in [LeanPool/GrassmannSupport/MinimumSupport.lean, line 330](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/GrassmannSupport/MinimumSupport.lean#L330): “For 2k ≤ n and d ≤ k, the minimum nonempty support of a degree-at-most-d Boolean function on the k-subspaces of a finite n-dimensional vector space is the Gaussian binomial coefficient counting k-subspaces through a fixed d-subspace.” Its source, as the card gives it: “Le, Theorem 1(2).”
- [`GrassmannMinSupport.nonneg_sum_ge_gaussBinom_mul`](https://leanpool.github.io/lean-pool/LeanPool/GrassmannSupport/MinimumSupport.html#GrassmannMinSupport.nonneg_sum_ge_gaussBinom_mul) (theorem; a main declaration), declared in [LeanPool/GrassmannSupport/MinimumSupport.lean, line 259](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/GrassmannSupport/MinimumSupport.lean#L259): “For a nonnegative real function of degree at most d, its sum over all k-subspaces is at least the same coefficient times its value at any fixed k-subspace.” Its source, as the card gives it: “Le, Theorem 1(1).”
- [`GrassmannMinSupport.min_support_d_intersecting`](https://leanpool.github.io/lean-pool/LeanPool/GrassmannSupport/MinimumSupport.html#GrassmannMinSupport.min_support_d_intersecting) (theorem; a main declaration), declared in [LeanPool/GrassmannSupport/MinimumSupport.lean, line 286](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/GrassmannSupport/MinimumSupport.lean#L286): “Any Boolean family of that minimum size and degree at most d has intersection dimension at least d between each pair of its members.” Its source, as the card gives it: “Le, Theorem 1(3), extended to the automatic case d = 0.”

## Project

- Authors: Linh V. H. Le.
- Source: *Minimum Support of Low-Degree Boolean Functions on Grassmann Graphs*, [doi:10.5281/zenodo.25106897](https://doi.org/10.5281/zenodo.25106897), [https://github.com/linh-math-proofs/filmus-ihringer-2612-11396-ia8ac0632/blob/e58f17ea32c7145521feaf0dbeeabfad40d8ffb3/RESEARCH_NOTE.pdf](https://github.com/linh-math-proofs/filmus-ihringer-2612-11396-ia8ac0632/blob/e58f17ea32c7145521feaf0dbeeabfad40d8ffb3/RESEARCH_NOTE.pdf).
- Project repository: [linh-math-proofs/filmus-ihringer-2612-11396-ia8ac0632](https://github.com/linh-math-proofs/filmus-ihringer-2612-11396-ia8ac0632), at commit [e58f17ea](https://github.com/linh-math-proofs/filmus-ihringer-2612-11396-ia8ac0632/tree/e58f17ea32c7145521feaf0dbeeabfad40d8ffb3).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05E30, 05D05.
- In Lean Pool: [LeanPool/GrassmannSupport](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/GrassmannSupport), from the card [LeanPool/projects/grassmann-support.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/grassmann-support.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/grassmann-support.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/grassmann-support.yaml)
- [Lean Pool at 8288221d: LeanPool/GrassmannSupport](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/GrassmannSupport)
