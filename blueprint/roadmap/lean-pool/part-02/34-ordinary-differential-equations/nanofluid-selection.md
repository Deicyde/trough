---
declaration: theorem
origin: cited
lean: Nanofluid.Spectrum.prop4_spectrum, Nanofluid.Uniqueness.prop4_S0_wellposed
statement: formalized
proof: formalized
---

# Selection, resonance and start-up in nanofluid boundary-layer energy equations

> Formalizes boundary-value problems for H'' + eps F H' + eps mu H = 0 on the half-line. It constructs slow and fast modes, characterizes selected solutions, and proves nonresonant truncation convergence and the Dirichlet ODE eigenvalue results for general admissible drift. It proves uniqueness for classical start-up solutions in the stated weighted L^2 class and constructs the nonresonant solution for F = xi, with decay below and growth above the first eigenvalue. It also certifies numerical values and develops general Sturm comparison results.

*Quoted from the card [LeanPool/projects/nanofluid-selection.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/nanofluid-selection.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Nanofluid.SelectedGeneral.prop3_selected`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/SelectedGeneral.html#Nanofluid.SelectedGeneral.prop3_selected) (theorem), declared in [LeanPool/NanofluidFormal/SelectedGeneral.lean, line 262](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/SelectedGeneral.lean#L262): “The selected problem (H(0) = 1, zero slow-mode amplitude) has a solution iff the fast mode does not vanish at the wall; it is then unique.” Its source, as the card gives it: “Proposition 5.3(1)”
- [`Nanofluid.Spectrum.prop4_spectrum`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/Spectrum.html#Nanofluid.Spectrum.prop4_spectrum) (theorem; a main declaration), declared in [LeanPool/NanofluidFormal/Spectrum.lean, line 1171](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/Spectrum.lean#L1171): “For each admissible drift and eps > 0, the square-integrable Dirichlet ODE eigenvalues form an infinite, unbounded, locally finite set. Each eigenspace is one-dimensional, the ground state is positive, and zero counts increase strictly.” Its source, as the card gives it: “Proposition 5.7”
- [`Nanofluid.GroundStateExistence.prop4_general`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/GroundStateExistence.html#Nanofluid.GroundStateExistence.prop4_general) (theorem), declared in [LeanPool/NanofluidFormal/GroundStateExistence.lean, line 818](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/GroundStateExistence.lean#L818): “For each admissible drift and eps > 0 there is a first eigenvalue q1 > 0 with a positive eigenfunction. A selected solution exists and is positive for q < q1, and every selected solution for q > q1 takes a negative value. On truncated domains, a classical cold start-up solution with stationary profile H_L obeys ||H(t) - H_L||^2 <= exp(-2(q1 - q)t) ||H_L||^2 in L^2_rho, uniformly in the domain length.” Its source, as the card gives it: “Proposition 5.8(1)–(3)”
- [`Nanofluid.Uniqueness.prop4_S0_wellposed`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/Uniqueness.html#Nanofluid.Uniqueness.prop4_S0_wellposed) (theorem; a main declaration), declared in [LeanPool/NanofluidFormal/Uniqueness.lean, line 801](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/Uniqueness.lean#L801): “For F = xi, eps > 0 and nonresonant mu >= 0 (mu not in {2, 4, 6, ...}), with q = eps mu and q1 = 2 eps, there is exactly one classical start-up solution in the locally time-bounded weighted L^2 class. For sufficiently large t its deviation from the selected solution is at most C xi exp(-(q1 - q)t) pointwise, and its squared weighted norm lies between c exp(-2(q1 - q)t) and C exp(-2(q1 - q)t). The rescaled deviation exp((q1 - q)t) (H - H_sel) tends to kappa xi exp(-eps xi^2/2) with kappa != 0. The deviation decays for q < q1 and grows at every xi > 0 for q > q1.” Its source, as the card gives it: “Theorem 5.9”
- [`Nanofluid.HermiteAll.prop5_selected_all`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/HermiteAll.html#Nanofluid.HermiteAll.prop5_selected_all) (theorem), declared in [LeanPool/NanofluidFormal/HermiteAll.lean, line 392](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/HermiteAll.lean#L392): “For F = xi + S, eps > 0 and mu >= 0, the selected solution exists exactly when the wall Hermite factor is nonzero. In that case the theorem gives the profile and its Nusselt number in terms of the real-order Hermite function.” Its source, as the card gives it: “Proposition 5.13(1)”
- [`Nanofluid.Sensitivity.prop1_flat`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/SensitivityPaper.html#Nanofluid.Sensitivity.prop1_flat) (theorem), declared in [LeanPool/NanofluidFormal/SensitivityPaper.lean, line 101](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/SensitivityPaper.lean#L101): “For an admissible flow with no volumetric heating, c > 0, Ra >= 0, and A6 > 0, the conductivity sensitivity satisfies 0 < d ln Nu / d ln A6 < A6/(A6 + Ra).” Its source, as the card gives it: “Proposition 3.1”
- [`ODE.sturm_comparison`](https://leanpool.github.io/lean-pool/LeanPool/NanofluidFormal/Upstream/Sturm.html#ODE.sturm_comparison) (theorem), declared in [LeanPool/NanofluidFormal/Upstream/Sturm.lean, line 327](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal/Upstream/Sturm.lean#L327): “Sturm comparison theorem for (P u')' + Q u = 0 in quasi-derivative form, with the equality case.” Its source, as the card gives it: “general ODE theory (Upstream/Sturm.lean)”

## Project

- Authors: Bibek Nagpal.
- Source: *Reliability of particle-shape rankings in nanofluid boundary-layer models: conductivity sensitivity, internal heating and far-field consistency* by Bibek Nagpal, [https://github.com/bibek-nagpal/nanofluid-boundary-layer-analysis/blob/78f95826fc664df092957a856c3b5771a8190390/paper/main.pdf](https://github.com/bibek-nagpal/nanofluid-boundary-layer-analysis/blob/78f95826fc664df092957a856c3b5771a8190390/paper/main.pdf).
- Project repository: [bibek-nagpal/nanofluid-formalization-lean](https://github.com/bibek-nagpal/nanofluid-formalization-lean), at commit [1e2e35c0](https://github.com/bibek-nagpal/nanofluid-formalization-lean/tree/1e2e35c001c6aabf8055bf7d6628538067e2c9f2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 34B40, 34B24, 35K20, 33C15.
- In Lean Pool: [LeanPool/NanofluidFormal](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal), from the card [LeanPool/projects/nanofluid-selection.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/nanofluid-selection.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/nanofluid-selection.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/nanofluid-selection.yaml)
- [Lean Pool at babbe95b: LeanPool/NanofluidFormal](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/NanofluidFormal)
