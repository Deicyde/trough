---
declaration: theorem
origin: cited
lean: PDE.CalculusOfVariations.exists_analytic_of_isLocalMinimizerOn, PDE.CalculusOfVariations.exists_analytic_minimizer_prescribed_boundary
statement: formalized
proof: formalized
---

# Analytic regularity of scalar energy minimizers

> For analytic scalar gradient energies with uniformly positive and bounded Hessian, proves that local Sobolev minimizers have analytic representatives satisfying the Euler–Lagrange equation. For a bounded open domain and any H¹ boundary datum, proves existence of a minimizer with that datum and an analytic representative in the interior. The development includes Sobolev approximation and extension, elliptic Hölder and smooth regularity, and estimates for analytic elliptic systems.

*Quoted from the card [LeanPool/projects/analytic-minimizers.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/analytic-minimizers.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PDE.CalculusOfVariations.exists_analytic_of_isLocalMinimizerOn`](https://leanpool.github.io/lean-pool/LeanPool/AnalyticMinimizers/CalculusOfVariations/LocalMinimizer/Analytic.html#PDE.CalculusOfVariations.exists_analytic_of_isLocalMinimizerOn) (theorem; a main declaration), declared in [LeanPool/AnalyticMinimizers/CalculusOfVariations/LocalMinimizer/Analytic.lean, line 114](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AnalyticMinimizers/CalculusOfVariations/LocalMinimizer/Analytic.lean#L114): “On an arbitrary open subset of finite-dimensional Euclidean space, a scalar local W¹˒² minimizer of the integral of an analytic gradient density with uniformly positive and bounded Hessian has an almost-everywhere equal representative that is real analytic on the open set and solves the Euler–Lagrange equation pointwise there.” Its source, as the card gives it: “PDEAtlas, pinned Analytic.lean, theorem exists_analytic_of_isLocalMinimizerOn.”
- [`PDE.CalculusOfVariations.exists_analytic_minimizer_prescribed_boundary`](https://leanpool.github.io/lean-pool/LeanPool/AnalyticMinimizers/CalculusOfVariations/LocalMinimizer/Analytic.html#PDE.CalculusOfVariations.exists_analytic_minimizer_prescribed_boundary) (theorem; a main declaration), declared in [LeanPool/AnalyticMinimizers/CalculusOfVariations/LocalMinimizer/Analytic.lean, line 171](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AnalyticMinimizers/CalculusOfVariations/LocalMinimizer/Analytic.lean#L171): “On a bounded open set, for the same class of densities and any H¹ boundary datum g, the energy attains its minimum over the affine class g + H¹₀. The minimizing Sobolev class has a representative that is analytic and solves the Euler–Lagrange equation in the interior.” Its source, as the card gives it: “PDEAtlas, pinned Analytic.lean, theorem exists_analytic_minimizer_prescribed_boundary.”

## Project

- Authors: Robert Joseph George, Changhe Yang, Peicong Song, Thomas Y. Hou, Anima Anandkumar.
- Source: *PDEAtlas, Analytic local minimizers of analytic uniformly convex gradient energies*, [https://github.com/lean-dojo/PDEAtlas/blob/69b65dd04186182aa355898ce14a82f2ba3a8834/PDE/CalculusOfVariations/LocalMinimizer/Analytic.lean](https://github.com/lean-dojo/PDEAtlas/blob/69b65dd04186182aa355898ce14a82f2ba3a8834/PDE/CalculusOfVariations/LocalMinimizer/Analytic.lean).
- Project repository: [lean-dojo/PDEAtlas](https://github.com/lean-dojo/PDEAtlas), at commit [69b65dd0](https://github.com/lean-dojo/PDEAtlas/tree/69b65dd04186182aa355898ce14a82f2ba3a8834).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 35B65, 35J20, 49N60.
- In Lean Pool: [LeanPool/AnalyticMinimizers](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AnalyticMinimizers), from the card [LeanPool/projects/analytic-minimizers.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/analytic-minimizers.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/analytic-minimizers.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/analytic-minimizers.yaml)
- [Lean Pool at 96955412: LeanPool/AnalyticMinimizers](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/AnalyticMinimizers)
