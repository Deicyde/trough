---
declaration: theorem
origin: cited
lean: Apex.finite_bound, Apex.lower, Apex.counterexample, Apex.fractional, Apex.sidorenko_cone, Apex.supersaturation, Apex.sidorenko_exact, Thresholds.Bezout.affine_bezout
statement: formalized
proof: formalized
---

# A counterexample to Lee's conjecture on apex hypergraphs

> Shows that the extremal number for the t-fold cone over the 4-uniform loose triangle has order t^(1/3)n^(14/3) when 3376 ≤ t ≤ n. The project computes the base triangle's Sidorenko exponent to refute the predicted exponent 33/7. It also proves a Sidorenko inequality, an explicit supersaturation bound and affine Bézout bounds for the algebraic construction.

*Quoted from the card [LeanPool/projects/lee-apex.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/lee-apex.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Apex.finite_bound`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Counterexample.html#Apex.finite_bound) (theorem; a main declaration), declared in [LeanPool/LeeApex/Counterexample.lean, line 46](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Counterexample.lean#L46): “The extremal number is at most ((t−1)^(1/3)n^(14/3) + 84n^4)/120 for positive t.”
- [`Apex.lower`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Lower.html#Apex.lower) (theorem; a main declaration), declared in [LeanPool/LeeApex/Lower.lean, line 63](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Lower.lean#L63): “For 3376 ≤ t ≤ n the extremal number is at least t^(1/3)n^(14/3)/48000.”
- [`Apex.counterexample`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Counterexample.html#Apex.counterexample) (theorem; a main declaration), declared in [LeanPool/LeeApex/Counterexample.lean, line 88](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Counterexample.lean#L88): “The 4-uniform loose triangle is partite, has Sidorenko exponent 7/2, and refutes the predicted extremal order.”
- [`Apex.fractional`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Supersaturation.html#Apex.fractional) (theorem; a main declaration), declared in [LeanPool/LeeApex/Supersaturation.lean, line 54](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Supersaturation.lean#L54): “For a 5-uniform host, the sum of the pth powers of common-apex counts is at least n^9 times the pth power of the density cutoff for real p ≥ 3/2. A positive injectivity index requires the base labels to be distinct.”
- [`Apex.sidorenko_cone`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Supersaturation.html#Apex.sidorenko_cone) (theorem; a main declaration), declared in [LeanPool/LeeApex/Supersaturation.lean, line 59](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Supersaturation.lean#L59): “The t-fold cone satisfies the Sidorenko inequality when t ≥ 2.”
- [`Apex.supersaturation`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Supersaturation.html#Apex.supersaturation) (theorem; a main declaration), declared in [LeanPool/LeeApex/Supersaturation.lean, line 77](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Supersaturation.lean#L77): “Gives a lower bound on labelled injective copies of the t-fold cone in a 5-uniform host when t ≥ 2.”
- [`Apex.sidorenko_exact`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Exponent.html#Apex.sidorenko_exact) (theorem; a main declaration), declared in [LeanPool/LeeApex/Exponent.lean, line 67](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Exponent.lean#L67): “The 4-uniform loose triangle has Sidorenko exponent 7/2.”
- [`Thresholds.Bezout.affine_bezout`](https://leanpool.github.io/lean-pool/LeanPool/LeeApex/Geometry/Bezout.html#Thresholds.Bezout.affine_bezout) (theorem; a main declaration), declared in [LeanPool/LeeApex/Geometry/Bezout.lean, line 221](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex/Geometry/Bezout.lean#L221): “Over an algebraically closed field, a finite polynomial system in finitely many variables has at most the product of the positive total-degree bounds many irreducible components. The finite-field construction applies the bound over the algebraic closure.”

## Project

- Authors: Bernardo Quintero.
- Source: *A counterexample to Lee's conjecture on apex hypergraphs* by Bernardo Quintero, [doi:10.5281/zenodo.25505126](https://doi.org/10.5281/zenodo.25505126), [https://hexagonmath.org/2612.05742v1](https://hexagonmath.org/2612.05742v1).
- Project repository: [king-tero/lee-apex-counterexample](https://github.com/king-tero/lee-apex-counterexample), at commit [0835e7ee](https://github.com/king-tero/lee-apex-counterexample/tree/0835e7ee4d57a80a2fed60a350712e9dda9475bb).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Bernardo Quintero directed the research and reviewed the work. The upstream disclosure credits AI assistance for the Lean formalization and verification.”
- License: Apache-2.0.
- MSC2020: 05C65, 05C35, 14G15.
- In Lean Pool: [LeanPool/LeeApex](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex), from the card [LeanPool/projects/lee-apex.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/lee-apex.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/lee-apex.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/lee-apex.yaml)
- [Lean Pool at e17b2049: LeanPool/LeeApex](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LeeApex)
