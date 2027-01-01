---
declaration: theorem
origin: cited
lean: SturmianEnergy.theorem_T1, SturmianEnergy.theorem_T3, SturmianEnergy.sander_sander_conjecture_6_1
statement: formalized
proof: formalized
---

# Sturmian minimizers and the sharp threshold for geometric pairwise energy

> For integers 2 ≤ r ≤ s and real p ≥ 2, classifies the minimizers of geometric pairwise energy over r-element subsets of {0, …, s − 1} as the canonical Sturmian configuration and its reflection. Explicit two-hole configurations establish sharpness for 1 < p < 2. For real p ≥ 2 and 3 ≤ r < s, the gap reduction of an admissible minimizer proves the framing conclusion of Sander and Sander and a stronger termination property. The library also proves identities and extremal results for binary digit-sum variance, Béjian–Faure discrepancy, and circulant Fourier energy.

*Quoted from the card [LeanPool/projects/sturmian-energy.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sturmian-energy.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SturmianEnergy.theorem_T1`](https://leanpool.github.io/lean-pool/LeanPool/SturmianEnergy/Classification.html#SturmianEnergy.theorem_T1) (theorem; a main declaration), declared in [LeanPool/SturmianEnergy/Classification.lean, line 357](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SturmianEnergy/Classification.lean#L357): “For integers 2 ≤ r ≤ s and real p ≥ 2, the canonical Sturmian configuration and its reflection are exactly the minimizers of geometric pairwise energy among admissible r-element subsets of {0, …, s − 1}.” Its source, as the card gives it: “Rolando, Theorem 1.1(1).”
- [`SturmianEnergy.theorem_T3`](https://leanpool.github.io/lean-pool/LeanPool/SturmianEnergy/Threshold.html#SturmianEnergy.theorem_T3) (theorem; a main declaration), declared in [LeanPool/SturmianEnergy/Threshold.lean, line 292](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SturmianEnergy/Threshold.lean#L292): “For every real p strictly between one and two, a two-hole competitor beats the canonical configuration at arbitrarily large sizes.” Its source, as the card gives it: “Rolando, Theorem 1.2 and its universal-threshold conclusion.”
- [`SturmianEnergy.sander_sander_conjecture_6_1`](https://leanpool.github.io/lean-pool/LeanPool/SturmianEnergy/SanderConjecture.html#SturmianEnergy.sander_sander_conjecture_6_1) (theorem; a main declaration), declared in [LeanPool/SturmianEnergy/SanderConjecture.lean, line 1908](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SturmianEnergy/SanderConjecture.lean#L1908): “For real p ≥ 2 and integers 3 ≤ r < s, take an admissible minimizer of geometric pairwise energy. When a defined gap-reduction iterate is unframed, every preceding iterate is defined and framed.” Its source, as the card gives it: “Rolando, Theorem 1.3(1), and Sander and Sander, Conjecture 6.1.”

## Project

- Authors: Christian Rolando.
- Source: *Sturmian minimizers of geometric pairwise energy, sharp threshold at p = 2, and proof of a conjecture of Sander and Sander*.
- Project repository: [LegatronX/sturmian-energy](https://github.com/LegatronX/sturmian-energy), at commit [f18f2a91](https://github.com/LegatronX/sturmian-energy/tree/f18f2a91c61e24c1ccfcec87dd684143e2a1ab20).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C50, 11A63, 11K38, 68R15.
- In Lean Pool: [LeanPool/SturmianEnergy](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SturmianEnergy), from the card [LeanPool/projects/sturmian-energy.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sturmian-energy.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/sturmian-energy.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sturmian-energy.yaml)
- [Lean Pool at e17b2049: LeanPool/SturmianEnergy](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SturmianEnergy)
