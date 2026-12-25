---
declaration: theorem
origin: cited
lean: BBL.Economy.Assumptions.theorem_1, BBL.Economy.Assumptions.theorem_2
statement: formalized
proof: formalized
---

# Nonstationarity and growth in the Benhabib–Bisin–Luo wealth model

> Proves that wealth grows almost surely and that the Benhabib–Bisin–Luo dynamics admit no stationary wealth distribution under the explosive-type hypothesis and a measurable optimal bequest rule. It also proves the spectral growth formula for mean wealth and concentration of relative wealth, and develops the finite-chain Poisson equation and ergodic theorem.

*Quoted from the card [LeanPool/projects/bbl-wealth.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/bbl-wealth.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BBL.Economy.Assumptions.theorem_1`](https://leanpool.github.io/lean-pool/LeanPool/BBLWealth/GrowthRate.html#BBL.Economy.Assumptions.theorem_1) (theorem; a main declaration), declared in [LeanPool/BBLWealth/GrowthRate.lean, line 133](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BBLWealth/GrowthRate.lean#L133): “In the common-lifetime model with an explosive self-transitioning type, there is no stationary wealth distribution and the almost-sure log growth rate is strictly positive.” Its source, as the card gives it: “Theorem 1 and equation (8)”
- [`BBL.Economy.Assumptions.theorem_2`](https://leanpool.github.io/lean-pool/LeanPool/BBLWealth/Relative.html#BBL.Economy.Assumptions.theorem_2) (theorem; a main declaration), declared in [LeanPool/BBLWealth/Relative.lean, line 546](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BBLWealth/Relative.lean#L546): “Under Theorem 1's hypotheses, with strictly positive integrable initial wealth, heterogeneous returns, and positive self-transition probabilities, mean wealth has a strictly higher asymptotic log growth rate than individual wealth almost surely. For every fraction p strictly between zero and one, the supremum of wealth shares held by measurable groups of population share at most p tends to one.” Its source, as the card gives it: “Theorem 2 and the top-share conclusion of its proof”

## Project

- Authors: Alexis Akira Toda.
- Source: *The Estimated Benhabib-Bisin-Luo Model Has No Stationary Wealth Distribution*, [arXiv:2612.29086](https://arxiv.org/abs/2612.29086).
- Project repository: [alexisakira/BBL-lean](https://github.com/alexisakira/BBL-lean), at commit [f4f82185](https://github.com/alexisakira/BBL-lean/tree/f4f821850156143ea9b523378f3431f5a2ceb331).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Upstream credits Claude Opus 5.5 on every mathematical source commit. Alexis Akira Toda authored the paper and directed the formalization.”
- License: Apache-2.0.
- MSC2020: 91B70, 60J10, 15B51.
- In Lean Pool: [LeanPool/BBLWealth](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BBLWealth), from the card [LeanPool/projects/bbl-wealth.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/bbl-wealth.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/bbl-wealth.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/bbl-wealth.yaml)
- [Lean Pool at 51313807: LeanPool/BBLWealth](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BBLWealth)
