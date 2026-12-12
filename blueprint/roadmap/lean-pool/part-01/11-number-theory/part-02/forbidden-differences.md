---
declaration: theorem
origin: cited
lean: ForbiddenDifferences.tendsto_forbidDiffMax_div, ForbiddenDifferences.exists_natDiffFree_upperNaturalDensity_eq, ForbiddenDifferences.exists_locallyIntersective_not_intersective, ForbiddenDifferences.forbidDiffMax_primeSet, ForbiddenDifferences.forbidDiffMax_posSquareSet_add_one, ForbiddenDifferences.intersectivityMeasure_posSquareSet_add_two_le, ForbiddenDifferences.forbidDiffMax_primeSubOne_eq_table2PrimeSubOneValue
statement: formalized
proof: formalized
---

# Forbidden differences, intersectivity, and clique certificates

> Develops Ruzsa's intersectivity measure, including convergence of finite extremal densities and realization as the upper natural density of a set of positive integers. It proves exact formulas for the prime and square-plus-one difference sets and uses verified maximum-clique certificates for exact finite counts involving shifted primes and squares.

*Quoted from the card [LeanPool/projects/forbidden-differences.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/forbidden-differences.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ForbiddenDifferences.tendsto_forbidDiffMax_div`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/RuzsaMeasure.html#ForbiddenDifferences.tendsto_forbidDiffMax_div) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/RuzsaMeasure.lean, line 893](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/RuzsaMeasure.lean#L893): “The largest proportion of integers in an initial segment that avoids a fixed set of pairwise differences tends to Ruzsa's intersectivity measure.” Its source, as the card gives it: “Theorem 2.1.”
- [`ForbiddenDifferences.exists_natDiffFree_upperNaturalDensity_eq`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/RuzsaMeasure.html#ForbiddenDifferences.exists_natDiffFree_upperNaturalDensity_eq) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/RuzsaMeasure.lean, line 901](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/RuzsaMeasure.lean#L901): “A set of positive integers avoiding those differences attains that measure as its upper natural density.” Its source, as the card gives it: “Theorem 2.1.”
- [`ForbiddenDifferences.exists_locallyIntersective_not_intersective`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/LocalIntersectivity.html#ForbiddenDifferences.exists_locallyIntersective_not_intersective) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/LocalIntersectivity.lean, line 703](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/LocalIntersectivity.lean#L703): “Local intersectivity can hold for a difference set of positive intersectivity measure. The construction uses the equidistribution of irrational rotations.” Its source, as the card gives it: “Section 2, following Definition 2.2.”
- [`ForbiddenDifferences.forbidDiffMax_primeSet`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/PrimeFormula.html#ForbiddenDifferences.forbidDiffMax_primeSet) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/PrimeFormula.lean, line 578](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/PrimeFormula.lean#L578): “The largest set in an initial segment with no prime differences has size equal to the ceiling of one quarter of the length, with the finite exceptions specified in the paper.” Its source, as the card gives it: “Theorem 1.2.”
- [`ForbiddenDifferences.forbidDiffMax_posSquareSet_add_one`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/SquareShiftOne.html#ForbiddenDifferences.forbidDiffMax_posSquareSet_add_one) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/SquareShiftOne.lean, line 884](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/SquareShiftOne.lean#L884): “Computes the extremal size for positive squares shifted by one, with a ceiling of one third and the paper's finite corrections.” Its source, as the card gives it: “Theorem 1.3.”
- [`ForbiddenDifferences.intersectivityMeasure_posSquareSet_add_two_le`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/SquareShiftTwo.html#ForbiddenDifferences.intersectivityMeasure_posSquareSet_add_two_le) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/SquareShiftTwo.lean, line 424](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/SquareShiftTwo.lean#L424): “The intersectivity measure for positive squares shifted by two is at most 38/149.” Its source, as the card gives it: “Section 3, following Theorem 3.2.”
- [`ForbiddenDifferences.forbidDiffMax_primeSubOne_eq_table2PrimeSubOneValue`](https://leanpool.github.io/lean-pool/LeanPool/ForbiddenDifferences/CliqueCascade.html#ForbiddenDifferences.forbidDiffMax_primeSubOne_eq_table2PrimeSubOneValue) (theorem; a main declaration), declared in [LeanPool/ForbiddenDifferences/CliqueCascade.lean, line 1453](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences/CliqueCascade.lean#L1453): “Verifies all exact extremal counts in Table 2 for primes shifted by minus one, through initial segments of length 500.” Its source, as the card gives it: “Section 4, Table 2.”

## Project

- Authors: Google DeepMind.
- Source: *Notes and computations on forbidden differences* by Christian Dean, Haley Havard, Elizabeth Hawkins, Patch Heard, Andrew Lott, Alex Rice, [arXiv:2508.03650v1](https://arxiv.org/abs/2508.03650v1).
- The card's note on its source: “The underlying 2025 preprint is CC BY 4.0. The Lean formalization and the imported density and equidistribution modules from PaperLib are Apache-2.0. The certificate formats come from the DeepMind Lean formalization. Section 4 of the paper gives the graph reduction and reported counts.”
- Project repository: [google-deepmind/formal-papers-2025](https://github.com/google-deepmind/formal-papers-2025), at commit [6ef2753c](https://github.com/google-deepmind/formal-papers-2025/tree/6ef2753ce1aa0af97ab518e696ca3cd9f6a75421).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11B30, 05C69, 68W30.
- In Lean Pool: [LeanPool/ForbiddenDifferences](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences), from the card [LeanPool/projects/forbidden-differences.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/forbidden-differences.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/forbidden-differences.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/forbidden-differences.yaml)
- [Lean Pool at 96955412: LeanPool/ForbiddenDifferences](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ForbiddenDifferences)
