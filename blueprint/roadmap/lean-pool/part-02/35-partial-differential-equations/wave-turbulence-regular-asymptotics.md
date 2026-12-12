---
declaration: theorem
origin: cited
lean: WaveTurbulence.regularAsymptotics
statement: formalized
proof: formalized
---

# Regular tree and couple asymptotics in wave turbulence

> Formalizes the corrected single-layer asymptotics for regular tree and couple kernels in Deng and Hani's long-time wave turbulence argument. The result covers square tori in dimension d ≥ 3 for 0 < γ < 1. It assumes a Schwartz-class wave kinetic solution with pointwise nonnegative initial data and a real C^{40d} input remainder satisfying the prescribed weighted derivative bound. It controls the approximation errors and the norms of the dominant factors. At zero input remainder in the current layer, summing the dominant couple approximations recovers the corresponding wave kinetic Taylor term.

*Quoted from the card [LeanPool/projects/wave-turbulence-regular-asymptotics.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/wave-turbulence-regular-asymptotics.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`WaveTurbulence.regularAsymptotics`](https://leanpool.github.io/lean-pool/LeanPool/WaveTurbulence/Frozen/Theorems/RegularAsymptotics.html#WaveTurbulence.regularAsymptotics) (theorem; a main declaration), declared in [LeanPool/WaveTurbulence/Frozen/Theorems/RegularAsymptotics.lean, line 75](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/WaveTurbulence/Frozen/Theorems/RegularAsymptotics.lean#L75): “On square tori of side length L in dimension d ≥ 3 with 0 < γ < 1, assume a Schwartz-class wave kinetic solution on the chosen interval with pointwise nonnegative initial data. The parameter choices follow WTPrefix. The real input remainder is C^{40d} and its weighted derivative norm S^{40d,40d} is at most L^{-θ_r}. For layers r ≤ p < D and order 2n with n ≤ N\_{p+1}^4, well-formed decoded regular couples and trees satisfy the approximation error bounds, and the dominant factors satisfy separate norm bounds. The tree estimate takes t > s and allows its lone leaf in a layer q' ≤ r. For r = p and zero input remainder, the equal-time sum of dominant couple approximations recovers the kinetic Taylor term for t in [p, p+1].” Its source, as the card gives it: “Proposition 6.6 (arXiv:2311.10082v2), with upstream errata E2a and m7”

## Project

- Authors: Scott Armstrong, Ahmed Bou-Rabee.
- Source: *Long time justification of wave turbulence theory*, [arXiv:2311.10082v2](https://arxiv.org/abs/2311.10082v2).
- Project repository: [scottnarmstrong/WaveTurbulence-dev](https://github.com/scottnarmstrong/WaveTurbulence-dev), at commit [139ea3aa](https://github.com/scottnarmstrong/WaveTurbulence-dev/tree/139ea3aa8612a59f3c271c78966aeea237bdc06b).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 35Q55, 35Q20, 82C40.
- In Lean Pool: [LeanPool/WaveTurbulence](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/WaveTurbulence), from the card [LeanPool/projects/wave-turbulence-regular-asymptotics.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/wave-turbulence-regular-asymptotics.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/wave-turbulence-regular-asymptotics.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/wave-turbulence-regular-asymptotics.yaml)
- [Lean Pool at 96955412: LeanPool/WaveTurbulence](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/WaveTurbulence)
