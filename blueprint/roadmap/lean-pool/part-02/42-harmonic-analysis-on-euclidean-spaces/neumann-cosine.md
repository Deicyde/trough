---
declaration: theorem
origin: cited
lean: NeumannCosine.Coefficients.hasSum_cosineCoeff, NeumannCosine.Sobolev.H2Neumann.H2.hasSum_cosineCoeff, NeumannCosine.Discrete.Laplacian.discreteCosineMode_exhaustion, NeumannCosine.Discrete.ModalMinimumLimit.discreteModalMin_tendsto
statement: formalized
proof: formalized
---

# Neumann cosine series and the discrete Neumann Laplacian

> Formalizes cosine-mode orthogonality and product integration on a positive-length interval, absolute coefficient summability and pointwise expansion for W^{2,1} and H² Neumann data, and a reflected-grid cosine eigenbasis. Proves convergence of the discrete eigenvalues and of positive-mode minima for objectives that are continuous and have a positive linear lower bound on the positive reals.

*Quoted from the card [LeanPool/projects/neumann-cosine.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/neumann-cosine.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`NeumannCosine.Coefficients.hasSum_cosineCoeff`](https://leanpool.github.io/lean-pool/LeanPool/NeumannCosine/Coefficients.html#NeumannCosine.Coefficients.hasSum_cosineCoeff) (theorem; a main declaration), declared in [LeanPool/NeumannCosine/Coefficients.lean, line 391](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/NeumannCosine/Coefficients.lean#L391): “Let w be a function on a positive-length interval with first derivative v on the interior. Assume w and v are absolutely continuous on the closed interval and v vanishes at both endpoints. Then the cosine series with coefficients of w sums to w at every point of the closed interval.” Its source, as the card gives it: “https://github.com/chenle02/neumann-cosine-lean/blob/5187281bb6acc011251d1ac0ebd051337affca1e/NeumannCosine/Coefficients.lean\#L380”
- [`NeumannCosine.Sobolev.H2Neumann.H2.hasSum_cosineCoeff`](https://leanpool.github.io/lean-pool/LeanPool/NeumannCosine/Sobolev/H2Neumann.html#NeumannCosine.Sobolev.H2Neumann.H2.hasSum_cosineCoeff) (theorem; a main declaration), declared in [LeanPool/NeumannCosine/Sobolev/H2Neumann.lean, line 153](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/NeumannCosine/Sobolev/H2Neumann.lean#L153): “Suppose w and its first two weak derivatives are square integrable on the interior of a positive-length interval. If the first weak derivative has a continuous representative on the closed interval that vanishes at both endpoints, then w agrees almost everywhere on the interior with a function continuous on the closed interval. The cosine series with coefficients of w sums to that function at every point there.” Its source, as the card gives it: “https://github.com/chenle02/neumann-cosine-lean/blob/5187281bb6acc011251d1ac0ebd051337affca1e/NeumannCosine/Sobolev/H2Neumann.lean\#L146”
- [`NeumannCosine.Discrete.Laplacian.discreteCosineMode_exhaustion`](https://leanpool.github.io/lean-pool/LeanPool/NeumannCosine/Discrete/Laplacian.html#NeumannCosine.Discrete.Laplacian.discreteCosineMode_exhaustion) (theorem; a main declaration), declared in [LeanPool/NeumannCosine/Discrete/Laplacian.lean, line 304](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/NeumannCosine/Discrete/Laplacian.lean#L304): “On a grid with at least one step and nonzero length, every real grid function is a finite linear combination of the cosine modes of the reflected three-point Neumann operator.” Its source, as the card gives it: “https://github.com/chenle02/neumann-cosine-lean/blob/5187281bb6acc011251d1ac0ebd051337affca1e/NeumannCosine/Discrete/Laplacian.lean\#L301”
- [`NeumannCosine.Discrete.ModalMinimumLimit.discreteModalMin_tendsto`](https://leanpool.github.io/lean-pool/LeanPool/NeumannCosine/Discrete/ModalMinimumLimit.html#NeumannCosine.Discrete.ModalMinimumLimit.discreteModalMin_tendsto) (theorem; a main declaration), declared in [LeanPool/NeumannCosine/Discrete/ModalMinimumLimit.lean, line 86](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/NeumannCosine/Discrete/ModalMinimumLimit.lean#L86): “On an interval of positive length, the minimum over discrete positive modes converges to the continuum positive-mode infimum if the real objective f is continuous at every positive real x and Kx ≤ f(x) for every positive real x for some K > 0.” Its source, as the card gives it: “https://github.com/chenle02/neumann-cosine-lean/blob/5187281bb6acc011251d1ac0ebd051337affca1e/NeumannCosine/Discrete/ModalMinimumLimit.lean\#L79”

## Project

- Authors: Le Chen.
- Source: *NeumannCosine: Neumann cosine series on an interval and the discrete Neumann Laplacian in Lean 4*, [doi:10.5281/zenodo.23488176](https://doi.org/10.5281/zenodo.23488176).
- Project repository: [chenle02/neumann-cosine-lean](https://github.com/chenle02/neumann-cosine-lean), at commit [5187281b](https://github.com/chenle02/neumann-cosine-lean/tree/5187281bb6acc011251d1ac0ebd051337affca1e).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 42A16, 46E35, 65N25.
- In Lean Pool: [LeanPool/NeumannCosine](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/NeumannCosine), from the card [LeanPool/projects/neumann-cosine.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/neumann-cosine.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/neumann-cosine.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/neumann-cosine.yaml)
- [Lean Pool at 96955412: LeanPool/NeumannCosine](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/NeumannCosine)
