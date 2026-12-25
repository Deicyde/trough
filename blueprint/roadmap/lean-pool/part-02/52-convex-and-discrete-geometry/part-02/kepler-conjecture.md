---
declaration: theorem
origin: cited
lean: Kepler.Spec.the_kepler_conjecture_e2e, Kepler.Spec.spherePackingConstant_three_eq, Kepler.Spec.leanEval_delta_three_eq
statement: formalized
proof: formalized
---

# The Kepler conjecture

> Proves the sharp density bound for congruent sphere packings in three dimensions and realizes the bound with a face-centered cubic packing. The development proves Flyspeck's finite-radius counting bound and derives two formulations of the optimal asymptotic density. The proof checks the graph enumeration, linear programming, and nonlinear inequality certificates in the Lean kernel.

*Quoted from the card [LeanPool/projects/kepler-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/kepler-conjecture.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Kepler.Spec.the_kepler_conjecture_e2e`](https://leanpool.github.io/lean-pool/LeanPool/Kepler/Spec.html#Kepler.Spec.the_kepler_conjecture_e2e) (theorem; a main declaration), declared in [LeanPool/Kepler/Spec.lean, line 28](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/Kepler/Spec.lean#L28): “For each set of points in Euclidean three-space at pairwise distance at least two, some constant c bounds the number in a ball of radius r by pi r^3 / sqrt 18 plus c r^2 for every r at least one.”
- [`Kepler.Spec.spherePackingConstant_three_eq`](https://leanpool.github.io/lean-pool/LeanPool/Kepler/Spec.html#Kepler.Spec.spherePackingConstant_three_eq) (theorem; a main declaration), declared in [LeanPool/Kepler/Spec.lean, line 56](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/Kepler/Spec.lean#L56): “The supremum over congruent packings of the limiting upper volume fraction in expanding balls is pi / sqrt 18, as an extended nonnegative real.”
- [`Kepler.Spec.leanEval_delta_three_eq`](https://leanpool.github.io/lean-pool/LeanPool/Kepler/Spec.html#Kepler.Spec.leanEval_delta_three_eq) (theorem; a main declaration), declared in [LeanPool/Kepler/Spec.lean, line 79](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/Kepler/Spec.lean#L79): “For pairwise disjoint open unit balls, the optimal limiting upper volume fraction in expanding balls is pi / sqrt 18, as a real.”

## Project

- Authors: Zhang Zhuo.
- Source: *A Single-Kernel Lean 4 Formalization of the Kepler Conjecture* by Zhang Zhuo, [paper](https://github.com/lispc/kepler-lean4/blob/a39b1d6fab61e38b9704a11701a5c4b9d022b3b2/paper/kepler_lean4.pdf).
- Project repository: [lispc/kepler-lean4](https://github.com/lispc/kepler-lean4), at commit [a39b1d6f](https://github.com/lispc/kepler-lean4/tree/a39b1d6fab61e38b9704a11701a5c4b9d022b3b2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Zhang Zhuo directed the development. The upstream decision log records LLM workers filling Phase 5 Lean proofs. The December 9 handoff identifies coding-agent lanes that delivered Lean proofs and mathematical bridges, including the WKGUESB two-dimensional proof. Section 7.4 of the release paper separately credits AI help with refactoring, porting, and certificate emitter scripting. See the [decision log\](https://github.com/lispc/kepler-lean4/blob/a39b1d6fab61e38b9704a11701a5c4b9d022b3b2/DECISIONS.md\#L489-L498) and the [handoff\](https://github.com/lispc/kepler-conjecture-lean4/blob/2bd5253bc6b0c06231a623e41f1a3e42101ded0c/docs/handoff-2026-12-09.md\#L17-L35).”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 52C17, 68V20.
- In Lean Pool: [LeanPool/Kepler](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/Kepler), from the card [LeanPool/projects/kepler-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/kepler-conjecture.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/kepler-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/kepler-conjecture.yaml)
- [Lean Pool at 51313807: LeanPool/Kepler](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/Kepler)
