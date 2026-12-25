---
declaration: theorem
origin: cited
lean: LiYau.Main.A_gaussian, LiYau.Main.B_semigroup_with_domain, LiYau.Main.C, LiYau.Main.D, LiYau.Main.CD_family, LiYau.Main.E, LiYau.Main.E_carnot
statement: formalized
proof: formalized
---

# Li–Yau inequalities on Dirichlet spaces

> The general Li–Yau theorems assume a regular strongly local symmetric Dirichlet form on a complete, locally compact, second-countable intrinsic metric space with a full-support, energy-dominant, sigma-finite Radon measure. They take a specified symmetric heat kernel of the form semigroup that is strictly positive and jointly continuous in the spatial variables at each positive time. The kernel inequality gives conservation, volume growth, Gaussian bounds, Poincaré inequalities, and gradient estimates. Local criteria are uniform across families of spaces with these data. The Lie-group application gives time-uniform gradient estimates for bracket-generating sub-Laplacians on connected groups of polynomial volume growth and bounds depending only on homogeneous dimension for Carnot groups.

*Quoted from the card [LeanPool/projects/li-yau-dirichlet.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/li-yau-dirichlet.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LiYau.Main.A_gaussian`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/MainTheorems.html#LiYau.Main.A_gaussian) (theorem; a main declaration), declared in [LeanPool/LiYau/MainTheorems.lean, line 97](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/MainTheorems.lean#L97): “Derives two-sided Gaussian bounds from a Li–Yau inequality for the intrinsic heat kernel of the Dirichlet form.”
- [`LiYau.Main.B_semigroup_with_domain`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/MainTheorems.html#LiYau.Main.B_semigroup_with_domain) (theorem; a main declaration), declared in [LeanPool/LiYau/MainTheorems.lean, line 141](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/MainTheorems.lean#L141): “Under the kernel Li–Yau inequality, proves an almost-everywhere gradient bound for the heat average of a form-domain datum and shows both are locally in the form domain.”
- [`LiYau.Main.C`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/MainTheorems.html#LiYau.Main.C) (theorem; a main declaration), declared in [LeanPool/LiYau/MainTheorems.lean, line 152](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/MainTheorems.lean#L152): “For a supplied heat kernel under the standing Dirichlet-space hypotheses, characterizes the uniform kernel inequality by elliptic, smoothing, and gradient conditions, each paired with volume doubling at the relevant scales.”
- [`LiYau.Main.D`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/MainTheorems.html#LiYau.Main.D) (theorem; a main declaration), declared in [LeanPool/LiYau/MainTheorems.lean, line 160](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/MainTheorems.lean#L160): “For a supplied heat kernel under the standing Dirichlet-space hypotheses, characterizes the uniform kernel inequality by three local criteria, namely Harnack with Poisson estimates, Harnack with gradient estimates, and local Li–Yau inequalities.”
- [`LiYau.Main.CD_family`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/AcrossSpaces.html#LiYau.Main.CD_family) (theorem; a main declaration), declared in [LeanPool/LiYau/AcrossSpaces.lean, line 407](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/AcrossSpaces.lean#L407): “Proves the kernel, elliptic, gradient, and local equivalences with common constants across a family of spaces and scales. Each space has the standing Dirichlet-form data and a specified heat kernel. The elliptic and gradient conditions include volume doubling.”
- [`LiYau.Main.E`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/MainTheorems.html#LiYau.Main.E) (theorem; a main declaration), declared in [LeanPool/LiYau/MainTheorems.lean, line 308](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/MainTheorems.lean#L308): “Gives time-uniform heat-semigroup gradient domination for left-invariant bracket-generating fields on a connected Lie group of polynomial volume growth with Haar measure.”
- [`LiYau.Main.E_carnot`](https://leanpool.github.io/lean-pool/LeanPool/LiYau/MainTheorems.html#LiYau.Main.E_carnot) (theorem; a main declaration), declared in [LeanPool/LiYau/MainTheorems.lean, line 313](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau/MainTheorems.lean#L313): “Bounds Carnot-group gradient costs in terms of homogeneous dimension.”

## Project

- Authors: Fabrice Baudoin.
- Source: *Li–Yau inequalities on Dirichlet spaces*, [doi:10.5281/zenodo.25274134](https://doi.org/10.5281/zenodo.25274134), [arXiv:2612.09973](https://arxiv.org/abs/2612.09973).
- Project repository: [fbaudoin/li-yau-lean](https://github.com/fbaudoin/li-yau-lean), at commit [e780995c](https://github.com/fbaudoin/li-yau-lean/tree/e780995c60101e9290ed83f9fd6253e7fdc8e753).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 35K08, 31C25, 58J35.
- In Lean Pool: [LeanPool/LiYau](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau), from the card [LeanPool/projects/li-yau-dirichlet.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/li-yau-dirichlet.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/li-yau-dirichlet.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/li-yau-dirichlet.yaml)
- [Lean Pool at 51313807: LeanPool/LiYau](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/LiYau)
