---
declaration: theorem
origin: cited
lean: UniformEMC.U1, UniformEMC.U2, FullEMC.emc_p_le_third, FullEMC.emc_eq_iff, FullEMC.csoka_countable, UniformEMC.EMC_all_n, FullEMC.csoka_near_diagonal
statement: formalized
proof: formalized
---

# The Erdős matching conjecture for families with no three pairwise disjoint sets

> Proves the sharp two-star bound and equality classification for uniform families in two ranges and for biased measure with 0 < p ≤ 1/3. The proof develops shifting, product-measure comparison, and stability estimates for uniform slices. The biased result also bounds the measure of families with fractional matching number below three and the tail of countable weighted sums of Bernoulli variables. For sufficiently large uniformity the size bound holds for every ground-set size. Five equal stakes give a counterexample to extending the biased formula to bias 0.38 and threshold 0.4.

*Quoted from the card [LeanPool/projects/erdos-matching-three.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/erdos-matching-three.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`UniformEMC.U1`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Uniform/Main.html#UniformEMC.U1) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Uniform/Main.lean, line 50](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Uniform/Main.lean#L50): “A family of r-element subsets of an n-element set with no three pairwise disjoint members has size at most C(n,r) − C(n−2,r) if r ≥ 1 and n ≥ 3r + 10√r. For r ≥ 2, equality holds precisely for two-stars.” Its source, as the card gives it: “Bence-Muk, Theorem U1.”
- [`UniformEMC.U2`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Uniform/Main.html#UniformEMC.U2) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Uniform/Main.lean, line 62](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Uniform/Main.lean#L62): “For all sufficiently large uniformities r and all n ≥ 3r + 1, the same sharp bound and equality classification hold.” Its source, as the card gives it: “Bence-Muk, Theorem U2.”
- [`FullEMC.emc_p_le_third`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Biased/Main.html#FullEMC.emc_p_le_third) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Biased/Main.lean, line 87](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Biased/Main.lean#L87): “A family omitting the empty set and having no three pairwise disjoint members has p-biased measure at most 1 − (1−p)² for 0 < p ≤ 1/3.” Its source, as the card gives it: “Bence-Muk, Theorem M. Lean also includes the empty ground set.”
- [`FullEMC.emc_eq_iff`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Biased/Main.html#FullEMC.emc_eq_iff) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Biased/Main.lean, line 417](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Biased/Main.lean#L417): “For the same families and biases, equality holds if and only if the family consists of all subsets meeting a fixed two-element set.” Its source, as the card gives it: “Bence-Muk, Theorem M. Lean also includes the empty ground set.”
- [`FullEMC.csoka_countable`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Biased/Corollaries.html#FullEMC.csoka_countable) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Biased/Corollaries.lean, line 502](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Biased/Corollaries.lean#L502): “For independent Bernoulli(p) variables with 0 < p ≤ 1/3 and nonnegative coefficients summing to one, the probability that the weighted sum is at least t > 1/3 is at most 1 − (1−p)².” Its source, as the card gives it: “Bence-Muk, upper bound in the proof of the Csóka corollary. The proof applies to every threshold t > 1/3, and the sharpness range ends at 1/2.”
- [`UniformEMC.EMC_all_n`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Uniform/Corollary.html#UniformEMC.EMC_all_n) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Uniform/Corollary.lean, line 227](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Uniform/Corollary.lean#L227): “For sufficiently large r and every n, a family of r-element subsets on n points with no three pairwise disjoint members has size at most max(C(3r−1,r), C(n,r) − C(n−2,r)).” Its source, as the card gives it: “Bence-Muk, Section 1.2, paragraph after Theorem 1.2, using Kleitman's bound at n = 3r.”
- [`FullEMC.csoka_near_diagonal`](https://leanpool.github.io/lean-pool/LeanPool/ErdosMatchingThree/Biased/Remarks.html#FullEMC.csoka_near_diagonal) (theorem; a main declaration), declared in [LeanPool/ErdosMatchingThree/Biased/Remarks.lean, line 74](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree/Biased/Remarks.lean#L74): “With Bernoulli bias 0.38 and threshold 0.4, five equal stakes give a strictly larger success probability than two half-stakes.”

## Project

- Authors: Daniel-Antoniu Bence-Muk.
- Source: *On the Erdős Matching Conjecture for Families with No Three Pairwise Disjoint Sets*, [doi:10.5281/zenodo.25019517](https://doi.org/10.5281/zenodo.25019517).
- Project repository: [bence-muk/emc-three-disjoint](https://github.com/bence-muk/emc-three-disjoint), at commit [bb5bce14](https://github.com/bence-muk/emc-three-disjoint/tree/bb5bce14e0ce6e09da767f16950c9037cb50c616).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05D05, 60C05.
- In Lean Pool: [LeanPool/ErdosMatchingThree](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree), from the card [LeanPool/projects/erdos-matching-three.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/erdos-matching-three.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/erdos-matching-three.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/erdos-matching-three.yaml)
- [Lean Pool at 8288221d: LeanPool/ErdosMatchingThree](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ErdosMatchingThree)
