---
declaration: theorem
origin: cited
lean: ProbabilityTheory.abs_measureReal_le_sub_cdf_le_fourthMoment, ProbabilityTheory.wassersteinEDist_one_isonormal_le_fourthMoment, ProbabilityTheory.fourthMoment_steinWeight_variance_le, ProbabilityTheory.three_le_integral_pow_four_of_mem_isonormalWienerChaos
statement: formalized
proof: formalized
---

# Quantitative fourth moment theorem on Gaussian Wiener chaos

> Proves the quantitative fourth moment theorem for an element of a fixed Wiener chaos of positive order for an isonormal Gaussian process with unit variance. Its distance to the standard normal law, in the Kolmogorov and first Wasserstein distances, is bounded by the square root of its fourth moment minus three, with explicit constants. The project builds the finite-dimensional and Hilbert-space Malliavin calculus behind the bound, including the Stein weight and hypercontractivity.

*Quoted from the card [LeanPool/projects/gaussian-fourth-moment.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gaussian-fourth-moment.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ProbabilityTheory.abs_measureReal_le_sub_cdf_le_fourthMoment`](https://leanpool.github.io/lean-pool/LeanPool/GaussianFourthMoment/FourthMoment.html#ProbabilityTheory.abs_measureReal_le_sub_cdf_le_fourthMoment) (theorem; a main declaration), declared in [LeanPool/GaussianFourthMoment/FourthMoment.lean, line 872](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GaussianFourthMoment/FourthMoment.lean#L872): “For F in the chaos of order q >= 1 with unit variance, the distribution function of F differs from that of the standard normal law by at most sqrt((q - 1) / (3 q) (E[F^4] - 3)) at every point.” Its source, as the card gives it: “Nourdin and Peccati (2009), Theorem 3.1, equation (3.37) in arXiv:0712.2940v5, with the fourth-moment bound from Nourdin's inequality (5.61).”
- [`ProbabilityTheory.wassersteinEDist_one_isonormal_le_fourthMoment`](https://leanpool.github.io/lean-pool/LeanPool/GaussianFourthMoment/FourthMoment.html#ProbabilityTheory.wassersteinEDist_one_isonormal_le_fourthMoment) (theorem; a main declaration), declared in [LeanPool/GaussianFourthMoment/FourthMoment.lean, line 888](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GaussianFourthMoment/FourthMoment.lean#L888): “Under the same hypotheses, the Wasserstein distance of order 1 to the standard normal law is at most sqrt(2 / pi) times the same quantity.” Its source, as the card gives it: “Nourdin and Peccati (2009), Theorem 3.1, equation (3.35) in arXiv:0712.2940v5, together with Nourdin's fourth-moment bound (5.61) and the sharper Stein factor recorded in Gaunt, arXiv:2410.05475v2, equation (1.4).”
- [`ProbabilityTheory.fourthMoment_steinWeight_variance_le`](https://leanpool.github.io/lean-pool/LeanPool/GaussianFourthMoment/FourthMoment.html#ProbabilityTheory.fourthMoment_steinWeight_variance_le) (theorem; a main declaration), declared in [LeanPool/GaussianFourthMoment/FourthMoment.lean, line 635](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GaussianFourthMoment/FourthMoment.lean#L635): “The fourth moment and the variance of the Stein weight are finite, and the mean square distance of the Stein weight to 1 is at most (q - 1) / (3 q) (E[F^4] - 3).” Its source, as the card gives it: “Inequality (5.61) of Lemma 5.3, with unit variance.”
- [`ProbabilityTheory.three_le_integral_pow_four_of_mem_isonormalWienerChaos`](https://leanpool.github.io/lean-pool/LeanPool/GaussianFourthMoment/FourthMoment.html#ProbabilityTheory.three_le_integral_pow_four_of_mem_isonormalWienerChaos) (theorem; a main declaration), declared in [LeanPool/GaussianFourthMoment/FourthMoment.lean, line 905](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GaussianFourthMoment/FourthMoment.lean#L905): “In a chaos of order q >= 2, an element with unit variance has fourth moment at least 3.” Its source, as the card gives it: “Consequence of Lemma 5.3.”

## Project

- Authors: Google DeepMind.
- Source: *Lectures on Gaussian approximations with Malliavin calculus* by Ivan Nourdin, [doi:10.1007/978-3-319-00321-4_1](https://doi.org/10.1007/978-3-319-00321-4_1), [arXiv:1203.4147](https://arxiv.org/abs/1203.4147).
- The card's note on its source: “The fourth moment theorem is due to Nualart and Peccati (Ann. Probab. 33, 2005, doi:10.1214/009117904000000621) and its quantitative form to Nourdin and Peccati (Probab. Theory Related Fields 145, 2009, doi:10.1007/s00440-008-0162-x). The source states the bound in total variation, with an extra factor 2, for multiple Wiener integrals. The formalized statements use the Kolmogorov and Wasserstein distances and define the chaos as the closed span of Hermite polynomials. The modules are ported from PaperLib release v4.36.0 (Apache-2.0), reduced to what the main results use.”
- Project repository: [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers), at commit [73c76b4b](https://github.com/google-deepmind/formal-papers/tree/73c76b4ba5589d4214cc55baeacc7d3984d29c86).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60F05, 60H07, 60G15.
- In Lean Pool: [LeanPool/GaussianFourthMoment](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GaussianFourthMoment), from the card [LeanPool/projects/gaussian-fourth-moment.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gaussian-fourth-moment.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/gaussian-fourth-moment.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gaussian-fourth-moment.yaml)
- [Lean Pool at e17b2049: LeanPool/GaussianFourthMoment](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GaussianFourthMoment)
