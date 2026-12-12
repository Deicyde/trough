---
declaration: theorem
origin: cited
lean: HuiskenMonotonicity.backwardHeatEquation_dimension_defect, HuiskenMonotonicity.tangentialDivergence_of_isNormalAlong, HuiskenMonotonicity.tangentialDivergence_tangentialPart_position, HuiskenMonotonicity.hasDerivAt_contracted_frameGram
statement: formalized
proof: formalized
---

# Heat kernel and local immersion calculus for Huisken's monotonicity formula

> Develops the surface-normalized backward Gaussian used in Huisken's proof. Its time derivative plus its ambient Laplacian equals the Gaussian times the difference of the surface and ambient dimensions divided by twice the time remaining. The local immersion calculus includes the orientation-free normal divergence identity, Beltrami's formula for the squared distance, and the time derivative of the Gram matrix contracted with fixed symmetric coefficients for a locally jointly twice-differentiable family. The derivative is twice the contraction of the velocity-derivative pairings with the same weights.

*Quoted from the card [LeanPool/projects/huisken-monotonicity.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/huisken-monotonicity.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`HuiskenMonotonicity.backwardHeatEquation_dimension_defect`](https://leanpool.github.io/lean-pool/LeanPool/HuiskenMonotonicity/HeatKernel.html#HuiskenMonotonicity.backwardHeatEquation_dimension_defect) (theorem; a main declaration), declared in [LeanPool/HuiskenMonotonicity/HeatKernel.lean, line 346](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HuiskenMonotonicity/HeatKernel.lean#L346): “Before the terminal time in a finite-dimensional real inner product space, the time derivative plus the spatial Laplacian of the Gaussian normalized with dimension n equals the Gaussian multiplied by the difference between n and the ambient dimension and divided by twice the time remaining.” Its source, as the card gives it: “Uses hasDerivAt_backwardHeatKernel_time in the pinned upstream HuiskenMonotonicity/HeatKernel.lean and TauCeti.laplacian_heatKernel after multiplication by the ratio of the Gaussian prefactors.”
- [`HuiskenMonotonicity.tangentialDivergence_of_isNormalAlong`](https://leanpool.github.io/lean-pool/LeanPool/HuiskenMonotonicity/TangentialCalculus.html#HuiskenMonotonicity.tangentialDivergence_of_isNormalAlong) (theorem; a main declaration), declared in [LeanPool/HuiskenMonotonicity/TangentialCalculus.lean, line 135](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HuiskenMonotonicity/TangentialCalculus.lean#L135): “For a parametrization C² at the point and a field differentiable there and normal along the parametrization in a neighborhood, the sum of pairings of the differentiated field with tangent vectors, weighted by arbitrary frame coefficients, is minus the pairing of the field with the second derivative contracted against the same coefficients. Inverse Gram weights give the geometric divergence in a tangent frame.” Its source, as the card gives it: “HuiskenMonotonicity/TangentialCalculus.lean in the pinned upstream revision.”
- [`HuiskenMonotonicity.tangentialDivergence_tangentialPart_position`](https://leanpool.github.io/lean-pool/LeanPool/HuiskenMonotonicity/TangentialCalculus.html#HuiskenMonotonicity.tangentialDivergence_tangentialPart_position) (theorem; a main declaration), declared in [LeanPool/HuiskenMonotonicity/TangentialCalculus.lean, line 427](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HuiskenMonotonicity/TangentialCalculus.lean#L427): “The tangential divergence of the tangential projection of the position vector equals the frame dimension plus the inner product of the position and normal mean curvature vectors. The frame spans the model space, the map is C² at the point, and the differentiable symmetric coefficients invert the Gram matrix near it.” Its source, as the card gives it: “HuiskenMonotonicity/TangentialCalculus.lean in the pinned upstream revision.”
- [`HuiskenMonotonicity.hasDerivAt_contracted_frameGram`](https://leanpool.github.io/lean-pool/LeanPool/HuiskenMonotonicity/MetricEvolution.html#HuiskenMonotonicity.hasDerivAt_contracted_frameGram) (theorem; a main declaration), declared in [LeanPool/HuiskenMonotonicity/MetricEvolution.lean, line 187](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HuiskenMonotonicity/MetricEvolution.lean#L187): “For a locally jointly C² space-time map, the time derivative of the Gram matrix contracted against fixed symmetric coefficients is twice the contraction of the spatial derivatives of the time velocity paired with the tangent vectors, using the same coefficients. With inverse Gram coefficients in a tangent frame at that instant, this is twice the geometric tangential divergence.” Its source, as the card gives it: “Combines hasDerivAt_frameGram, the local mixed-derivative identity, and trace_frameGram_deriv_eq_two_mul_tangentialDivergence from HuiskenMonotonicity/MetricEvolution.lean in the pinned upstream revision.”

## Project

- Authors: Kashif Rasul.
- Source: *Asymptotic behavior for singularities of the mean curvature flow*, [doi:10.4310/jdg/1214444099](https://doi.org/10.4310/jdg/1214444099).
- The card's note on its source: “This import covers the surface-normalized Gaussian and local immersion calculus used in the proof of Theorem 3.1. The full upstream proof was completed at revision 47c28affbeaebb8af7650dc5267d397f20354b66 on October 8, 2026. The port derives the dimension-defect identity using the pinned Tau Ceti heat-kernel Laplacian and the upstream time derivative. The matching dimension recovers the auxiliary backward heat equation.”
- Project repository: [kashif/huisken-monotonicity](https://github.com/kashif/huisken-monotonicity), at commit [3d4cea4e](https://github.com/kashif/huisken-monotonicity/tree/3d4cea4e3c1d665e0d39683325bdcf3d434a734c).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 53E10, 53A07, 35K08.
- In Lean Pool: [LeanPool/HuiskenMonotonicity](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HuiskenMonotonicity), from the card [LeanPool/projects/huisken-monotonicity.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/huisken-monotonicity.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/huisken-monotonicity.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/huisken-monotonicity.yaml)
- [Lean Pool at 96955412: LeanPool/HuiskenMonotonicity](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/HuiskenMonotonicity)
