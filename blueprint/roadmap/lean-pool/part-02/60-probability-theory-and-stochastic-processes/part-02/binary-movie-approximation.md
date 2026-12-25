---
declaration: theorem
origin: cited
lean: C195.WitnessExact.frozenRateWithExactObservables
statement: formalized
proof: formalized
---

# Sharp resource costs for approximating a reversible binary movie

> For the prescribed reversible binary process and fixed positive design parameters, the infima of stationary entropy production, mean jump rate and peak escape rate over finite stationary hidden models in the fixed-window total-variation ball have matching orders ε⁻¹, ε⁻¹ and ε⁻². A single finite witness realizes the three upper bounds and the stated exact observable constraints.

*Quoted from the card [LeanPool/projects/binary-movie-approximation.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/binary-movie-approximation.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C195.WitnessExact.frozenRateWithExactObservables`](https://leanpool.github.io/lean-pool/LeanPool/BinaryMovieApproximation/WitnessExact.html#C195.WitnessExact.frozenRateWithExactObservables) (theorem; a main declaration), declared in [LeanPool/BinaryMovieApproximation/WitnessExact.lean, line 853](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BinaryMovieApproximation/WitnessExact.lean#L853): “Fix the design of Eq. (4), including the cutoff on the two positive times and the strict bound on the short window. For all sufficiently small positive ε, the three fixed-window resource optima satisfy the matching lower and upper bounds of Eq. (5). One finite irreducible model with bidirectional edges attains all three upper bounds within the same total-variation tolerance. Its observed law is exactly reversible; its half occupations and directional crossing intensities, prescribed Palm products and persistent nonproduct marginal hold for that same witness. The ideal short movie equals the equilibrium telegraph; the finite witness only approximates it.” Its source, as the card gives it: “Hexagon Math 2612.03983v1, Theorem 1 (including Eq. (5)) and Appendix A.”

## Project

- Authors: Mark Gladden.
- Source: *The dissipation cost of approximating a reversible binary movie* by Mark Gladden, [https://github.com/VanGogh7777/c195-lean/blob/02893e5b539867561b83e75a5006f56c08046745/LeanPool/BinaryMovieApproximation/WitnessExact.lean](https://github.com/VanGogh7777/c195-lean/blob/02893e5b539867561b83e75a5006f56c08046745/LeanPool/BinaryMovieApproximation/WitnessExact.lean), [paper](https://hexagonmath.org/2612.03983v1).
- Project repository: [VanGogh7777/c195-lean](https://github.com/VanGogh7777/c195-lean), at commit [02893e5b](https://github.com/VanGogh7777/c195-lean/tree/02893e5b539867561b83e75a5006f56c08046745).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60J27, 82C05.
- In Lean Pool: [LeanPool/BinaryMovieApproximation](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BinaryMovieApproximation), from the card [LeanPool/projects/binary-movie-approximation.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/binary-movie-approximation.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/binary-movie-approximation.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/binary-movie-approximation.yaml)
- [Lean Pool at 51313807: LeanPool/BinaryMovieApproximation](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/BinaryMovieApproximation)
