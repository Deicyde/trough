---
declaration: theorem
origin: cited
lean: Ye2612.exists_pm1_circuits_below_r0, Ye2612.theorem1_exponent_le, Ye2612.theorem1_question1228
statement: formalized
proof: formalized
---

# Signed depth-two circuits for partial match

> Constructs depth-two factorizations of partial-match matrices with integer coefficients in −1, 0, 1. The maximum degree gives the exact-integer circuit exponent bound 47/160, strictly below the Fredman–Volper covering exponent. The proof uses tensor products, query slices, probabilistic covering, and a rational certificate for logarithmic inequalities.

*Quoted from the card [LeanPool/projects/partial-match-circuits.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/partial-match-circuits.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Ye2612.exists_pm1_circuits_below_r0`](https://leanpool.github.io/lean-pool/LeanPool/PartialMatchCircuits/Main.html#Ye2612.exists_pm1_circuits_below_r0) (theorem; a main declaration), declared in [LeanPool/PartialMatchCircuits/Main.lean, line 283](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PartialMatchCircuits/Main.lean#L283): “For positive multiples N of 2,000,000, there is a signed depth-two factorization of the partial-match matrix of size parameter N with maximum degree bounded by a polynomial in N times 2^(47N/160).” Its source, as the card gives it: “Linh V. H. Le, RESEARCH_NOTE.pdf at the pinned source revision, Theorem 1.”
- [`Ye2612.theorem1_exponent_le`](https://leanpool.github.io/lean-pool/LeanPool/PartialMatchCircuits/Main.html#Ye2612.theorem1_exponent_le) (theorem; a main declaration), declared in [LeanPool/PartialMatchCircuits/Main.lean, line 488](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PartialMatchCircuits/Main.lean#L488): “The exact integer maximum-degree exponent of the partial-match matrix is at most 47/160.” Its source, as the card gives it: “Linh V. H. Le, RESEARCH_NOTE.pdf at the pinned source revision, Theorem 1.”
- [`Ye2612.theorem1_question1228`](https://leanpool.github.io/lean-pool/LeanPool/PartialMatchCircuits/Main.html#Ye2612.theorem1_question1228) (theorem; a main declaration), declared in [LeanPool/PartialMatchCircuits/Main.lean, line 598](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PartialMatchCircuits/Main.lean#L598): “The exact integer maximum-degree exponent is strictly below the Fredman–Volper exponent.” Its source, as the card gives it: “Linh V. H. Le, RESEARCH_NOTE.pdf at the pinned source revision, Theorem 1, proving the strict exponent inequality in Lixi Ye’s arXiv:2612.05835v1, Question 12.28.”

## Project

- Authors: Linh V. H. Le.
- Source: *Exact −1, 0, +1 linear circuits for partial match below the Fredman–Volper exponent*.
- Project repository: [linh-math-proofs/ye-2612-05835-q1228](https://github.com/linh-math-proofs/ye-2612-05835-q1228), at commit [07243e70](https://github.com/linh-math-proofs/ye-2612-05835-q1228/tree/07243e70a265d655c95c72769972d828f64d123e).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 68Q06, 68Q17, 05D05, 15A23.
- In Lean Pool: [LeanPool/PartialMatchCircuits](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PartialMatchCircuits), from the card [LeanPool/projects/partial-match-circuits.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/partial-match-circuits.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/partial-match-circuits.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/partial-match-circuits.yaml)
- [Lean Pool at e17b2049: LeanPool/PartialMatchCircuits](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PartialMatchCircuits)
