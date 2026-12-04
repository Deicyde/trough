---
declaration: theorem
origin: cited
lean: C149.GeneralPhysicalProfileLimit.four_physical_profiles_tendsto_palomar, C149Pilot.Qubit.profile_eq_sixBranchValue, C149Pilot.Envelope.contact_unique, C149Pilot.Allocation.repeated_profile_eq_allocationValue, C149Pilot.Optimizer.exists_simultaneous_optimizer_and_dual, C149Pilot.Algebraic.graph_isRationalSemialgebraic
statement: formalized
proof: formalized
---

# Unequal-noise information profiles with a prescribed quantum helper spectrum

> Formalizes the prescribed-spectrum profile limit for a fixed finite faithful trace-one helper and noisy binary preparations in canonical qubit coordinates. The selected results cover qubit branches, a condition-number envelope, repeated-spectrum allocation and rounding, and a simultaneous optimizer. In fixed finite dimension, the leading optimum graph on the physical domain is rational semialgebraic. Its values are algebraic when the helper entries and scalar controls, including the input rate, are algebraic.

*Quoted from the card [LeanPool/projects/prescribed-quantum-helper-spectrum.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/prescribed-quantum-helper-spectrum.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C149.GeneralPhysicalProfileLimit.four_physical_profiles_tendsto_palomar`](https://leanpool.github.io/lean-pool/LeanPool/C149/Venue/Solution.html#C149.GeneralPhysicalProfileLimit.four_physical_profiles_tendsto_palomar) (theorem; a main declaration), declared in [LeanPool/C149/Venue/Solution.lean, line 33](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149/Venue/Solution.lean#L33): “Fix a finite faithful trace-one helper and noisy binary preparations satisfying the article's noise bounds in canonical qubit coordinates. For an eventually nonnegative input path with a finite limiting normalized rate, the normalized exact and budget profiles for both faithful and supported inputs converge to the same prescribed-spectrum matrix optimum.” Its source, as the card gives it: “C149 v0.6, Section 3, Theorem 1.”
- [`C149Pilot.Qubit.profile_eq_sixBranchValue`](https://leanpool.github.io/lean-pool/LeanPool/C149/Venue/SolutionQubit.html#C149Pilot.Qubit.profile_eq_sixBranchValue) (theorem; a main declaration), declared in [LeanPool/C149/Venue/SolutionQubit.lean, line 32](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149/Venue/SolutionQubit.lean#L32): “For nonnegative input rates, the qubit matrix optimum equals a uniform form of the six-branch formula. It includes the equal-eigenvalue and equal-noise cases and extends to zero preparation overlap.” Its source, as the card gives it: “C149 v0.6, Section 4, Theorem 2 (uniform extension).”
- [`C149Pilot.Envelope.contact_unique`](https://leanpool.github.io/lean-pool/LeanPool/C149/Venue/SolutionEnvelope.html#C149Pilot.Envelope.contact_unique) (theorem; a main declaration), declared in [LeanPool/C149/Venue/SolutionEnvelope.lean, line 69](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149/Venue/SolutionEnvelope.lean#L69): “For a nontracial qubit helper, overlap 0 < c < 1, and noise exponents 0 < α < β, the normalized contact equation has a unique root in (zₛ, 1).” Its source, as the card gives it: “C149 v0.6, Section 5, Theorem 3.”
- [`C149Pilot.Allocation.repeated_profile_eq_allocationValue`](https://leanpool.github.io/lean-pool/LeanPool/C149/Venue/SolutionAllocation.html#C149Pilot.Allocation.repeated_profile_eq_allocationValue) (theorem; a main declaration), declared in [LeanPool/C149/Venue/SolutionAllocation.lean, line 79](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149/Venue/SolutionAllocation.lean#L79): “The repeated-spectrum profile equals the scalar average allocation value under the stated sufficient anchor.” Its source, as the card gives it: “C149 v0.6, Section 6, Theorem 4.”
- [`C149Pilot.Optimizer.exists_simultaneous_optimizer_and_dual`](https://leanpool.github.io/lean-pool/LeanPool/C149/Venue/SolutionOptimizer.html#C149Pilot.Optimizer.exists_simultaneous_optimizer_and_dual) (theorem; a main declaration), declared in [LeanPool/C149/Venue/SolutionOptimizer.lean, line 37](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149/Venue/SolutionOptimizer.lean#L37): “One maximizing tuple realizes the rate and comparison-effect reductions and attains the inner scalar dual minimum. This extends the optimizer and dual analysis to finite positive-definite helpers without trace normalization, overlap 0 ≤ c < 1, noise exponents 0 ≤ α ≤ β, and nonnegative input rate.” Its source, as the card gives it: “C149 v0.6, Appendix D.1–D.2 (extension).”
- [`C149Pilot.Algebraic.graph_isRationalSemialgebraic`](https://leanpool.github.io/lean-pool/LeanPool/C149/Venue/SolutionAlgebraic.html#C149Pilot.Algebraic.graph_isRationalSemialgebraic) (theorem; a main declaration), declared in [LeanPool/C149/Venue/SolutionAlgebraic.lean, line 34](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149/Venue/SolutionAlgebraic.lean#L34): “The physical-domain leading optimum graph is rational semialgebraic in fixed finite dimension.” Its source, as the card gives it: “C149 v0.6, Appendix D.3.”

## Project

- Authors: Mark Gladden.
- Source: *Unequal-noise information profiles with a prescribed quantum helper spectrum*, [paper](https://github.com/VanGogh7777/c149-lean/blob/6c8692af7997d84c59712e14bc4d19ec93893386/paper/c149_manuscript_v0_6_finaldraft.pdf).
- Project repository: [VanGogh7777/c149-lean](https://github.com/VanGogh7777/c149-lean), at commit [795421d2](https://github.com/VanGogh7777/c149-lean/tree/795421d288250accb0e9cb981c9688e731d7b2f6).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P47, 81P17.
- In Lean Pool: [LeanPool/C149](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149), from the card [LeanPool/projects/prescribed-quantum-helper-spectrum.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/prescribed-quantum-helper-spectrum.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/prescribed-quantum-helper-spectrum.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/prescribed-quantum-helper-spectrum.yaml)
- [Lean Pool at babbe95b: LeanPool/C149](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/C149)
