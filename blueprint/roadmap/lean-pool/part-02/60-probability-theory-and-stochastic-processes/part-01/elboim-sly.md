---
declaration: theorem
origin: cited
lean: ElboimSly.root_R2, ElboimSly.root_R1, ElboimSly.ind_main, ElboimSly.existsUnique_trajectories, ElboimSly.interchangePi_bijective, ElboimSly.poisson_kmt_coupling, ElboimSly.x1theta_coupling
statement: formalized
proof: formalized
---

# Infinite cycles in the interchange process in five dimensions

> For sufficiently large time, the interchange process on the integer lattice in dimension at least five produces a permutation with an infinite cycle almost surely. The probability that the origin lies on a finite cycle is less than twice the reciprocal of time. The construction includes existence and uniqueness of trajectories, bijectivity of the resulting permutation, multiscale estimates for cyclic walks and their regeneration, and strong approximation results for Poisson increments and sums of independent, identically distributed sign-symmetric vectors with normalized second moments.

*Quoted from the card [LeanPool/projects/elboim-sly.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/elboim-sly.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ElboimSly.root_R2`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/RootR2.html#ElboimSly.root_R2) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/RootR2.lean, line 34](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/RootR2.lean#L34): “In dimension at least five, for all sufficiently large times the interchange process on the integer lattice has an infinite cycle almost surely.” Its source, as the card gives it: “Elboim and Sly, Theorem 1”
- [`ElboimSly.root_R1`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/RootR1.html#ElboimSly.root_R1) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/RootR1.lean, line 35](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/RootR1.lean#L35): “In the same regime, the probability that the origin lies on a finite cycle is bounded by twice the reciprocal of time.” Its source, as the card gives it: “Elboim and Sly, proof of Theorem 1”
- [`ElboimSly.ind_main`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/IndMain.html#ElboimSly.ind_main) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/IndMain.lean, line 28](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/IndMain.lean#L28): “In dimension at least five and at sufficiently large interchange time, the five estimates hold at scales t₀ 4^n for n ≥ n₀ with n₀ ≥ 10 and 1 < t₀ ≤ 4. H1–H4 concern the regenerated cyclic walk, with exponent 41/100 in the Brownian coupling in H4. H5 compares two cyclic walks in one shared environment over the reduced time horizon.” Its source, as the card gives it: “Elboim and Sly, Theorem 3.2 with coupling exponent 41/100”
- [`ElboimSly.existsUnique_trajectories`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/ExistsUniqueTrajectories.html#ElboimSly.existsUnique_trajectories) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/ExistsUniqueTrajectories.lean, line 44](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/ExistsUniqueTrajectories.lean#L44): “Every good clock configuration determines unique particle trajectories.” Its source, as the card gives it: “Upstream README, "The model", and Elboim and Sly, Section 2”
- [`ElboimSly.interchangePi_bijective`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/InterchangePiBijective.html#ElboimSly.interchangePi_bijective) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/InterchangePiBijective.lean, line 29](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/InterchangePiBijective.lean#L29): “For a good clock configuration the interchange map at every nonnegative time is bijective.” Its source, as the card gives it: “Upstream README, "The model", and Elboim and Sly, Section 2”
- [`ElboimSly.poisson_kmt_coupling`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/PoissonKmtCoupling.html#ElboimSly.poisson_kmt_coupling) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/PoissonKmtCoupling.lean, line 30](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/PoissonKmtCoupling.lean#L30): “For each finite horizon N, independent Poisson(1) increments, after centering, admit a joint law with independent standard Gaussian increments. For positive constants C, K and λ uniform in N, the probability that the maximum absolute partial-sum error reaches C log N + x is at most K exp(-λx) for x ≥ 0.” Its source, as the card gives it: “Komlós, Major and Tusnády, Theorem 1 specialized to Poisson increments”
- [`ElboimSly.x1theta_coupling`](https://leanpool.github.io/lean-pool/LeanPool/ElboimSly/Frozen/Theorems/X1ThetaCoupling.html#ElboimSly.x1theta_coupling) (theorem; a main declaration), declared in [LeanPool/ElboimSly/Frozen/Theorems/X1ThetaCoupling.lean, line 30](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly/Frozen/Theorems/X1ThetaCoupling.lean#L30): “In positive dimension and for sufficiently large sample size ℓ, partial sums of independent, identically distributed vectors admit a coupling to independent standard Gaussian increments. The input law is invariant under every coordinatewise choice of signs. Each input coordinate has unit second moment. The input sup norm is almost surely bounded by M with 1 ≤ M ≤ (log ℓ)^3. The coupling gives the approximation bound used in the multiscale induction.” Its source, as the card gives it: “Upstream errata, Deviation 11, substitute for Elboim and Sly, Theorem 7.5”

## Project

- Authors: Scott Armstrong, Ahmed Bou-Rabee.
- Source: *Infinite cycles in the interchange process in five dimensions*, [arXiv:2211.17023v3](https://arxiv.org/abs/2211.17023v3).
- Project repository: [scottnarmstrong/elboim-sly](https://github.com/scottnarmstrong/elboim-sly), at commit [3191c5f9](https://github.com/scottnarmstrong/elboim-sly/tree/3191c5f9c55c0662ee0bc92b8c79ff27f22f7d46).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60K35, 82B20, 60G50, 60J65.
- In Lean Pool: [LeanPool/ElboimSly](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly), from the card [LeanPool/projects/elboim-sly.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/elboim-sly.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/elboim-sly.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/elboim-sly.yaml)
- [Lean Pool at 96955412: LeanPool/ElboimSly](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ElboimSly)
