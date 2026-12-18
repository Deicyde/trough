---
declaration: theorem
origin: cited
lean: Dent.Inference.scalar_read, Dent.Inference.material_window, Dent.Inference.scalar_witness, Dent.Inference.zero_tail, Dent.Dynamic.clocks, Dent.Dynamic.audit, Dent.Dynamic.local_balance, Dent.Dynamic.criterion, Dent.Dynamic.opposite, Dent.Dynamic.no_floor
statement: formalized
proof: formalized
---

# Material clock reconstruction and opposite inference errors on a C19 lattice

> Three material intensities and two coherent sum intensities recover the radial source in a transverse C19 history. A finite-region balance characterizes the integrated error relative to forward site energy. Equal readings can give opposite errors even after spatial summation. For compact initial data the full error cannot stay uniformly positive forever. At release in the aligned family, the inferred central source cancels against the inferred source on the neighboring shell.

*Quoted from the card [LeanPool/projects/c19-clock-bias.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c19-clock-bias.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 10 main results, each with its informal statement quoted from the card. The scan finds 10 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Dent.Inference.scalar_read`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Inference.html#Dent.Inference.scalar_read) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Inference.lean, line 151](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Inference.lean#L151): “On aligned layers with a live middle sample, three local intensities and two squared changes recover the magnitude clock.”
- [`Dent.Inference.material_window`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Inference.html#Dent.Inference.material_window) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Inference.lean, line 77](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Inference.lean#L77): “Every sufficiently small positive launch in the prepared family admits robust opposite biases in the ratio readout and exact cancellation between the inferred central and neighboring-shell sources at release.”
- [`Dent.Inference.scalar_witness`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Inference.html#Dent.Inference.scalar_witness) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Inference.lean, line 190](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Inference.lean#L190): “Two finite launches give one locally reconstructed estimate exceeding twice one central energy increment and lying below the other.”
- [`Dent.Inference.zero_tail`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Exterior.html#Dent.Inference.zero_tail) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Exterior.lean, line 85](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Exterior.lean#L85): “At each finite step the compact launch has zero extra asymptotic inverse-distance clock coefficient.”
- [`Dent.Dynamic.clocks`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Readout.html#Dent.Dynamic.clocks) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Readout.lean, line 142](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Readout.lean#L142): “Three consecutive samples of material intensity and coherent sums recover the radial substrate response under the transverse step.”
- [`Dent.Dynamic.audit`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Reconstruction.html#Dent.Dynamic.audit) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Reconstruction.lean, line 147](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Reconstruction.lean#L147): “In a free history with both initial substrate layers fixed at the uniform reference value 19, material intensities, spatial quadratures and temporal beats reconstruct the full forward site energy.”
- [`Dent.Dynamic.local_balance`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Balance.html#Dent.Dynamic.local_balance) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Balance.lean, line 92](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Balance.lean#L92): “The site error equals a temporal endpoint difference plus directed transfer minus a nonnegative cost.”
- [`Dent.Dynamic.criterion`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/FiniteRegion.html#Dent.Dynamic.criterion) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/FiniteRegion.lean, line 226](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/FiniteRegion.lean#L226): “For finite initial support and an origin-centered box covering the full influence region and its quiet outer rim, accumulated surplus is positive exactly when the endpoint drop exceeds the total cost.”
- [`Dent.Dynamic.opposite`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Pulse.html#Dent.Dynamic.opposite) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Pulse.lean, line 120](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Pulse.lean#L120): “Two free pulse histories give the same source readings everywhere at one sample and opposite errors summed over every origin-centered box of radius at least one.”
- [`Dent.Dynamic.no_floor`](https://leanpool.github.io/lean-pool/LeanPool/C19ClockBias/Persistence.html#Dent.Dynamic.no_floor) (theorem; a main declaration), declared in [LeanPool/C19ClockBias/Persistence.lean, line 91](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias/Persistence.lean#L91): “For every compact perturbation, time threshold and positive bound, at some later or equal sample the full signed error is below that bound.”

## Project

- Authors: G. D. Partin.
- Source: *Material reconstruction and finite-region bounds for transient C19 source inference* by G. D. Partin, [https://github.com/gpartin/LeanDarkMatterDerivation/blob/34b308e4577e994d96ac55c60df7e257d4cfa790/DYNAMIC_INFERENCE.md](https://github.com/gpartin/LeanDarkMatterDerivation/blob/34b308e4577e994d96ac55c60df7e257d4cfa790/DYNAMIC_INFERENCE.md).
- Project repository: [gpartin/LeanDarkMatterDerivation](https://github.com/gpartin/LeanDarkMatterDerivation), at commit [34b308e4](https://github.com/gpartin/LeanDarkMatterDerivation/tree/34b308e4577e994d96ac55c60df7e257d4cfa790).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “G. D. Partin directed the research and selected the framework. AI produced most of the proofs and the port.”
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 39A12, 65M06.
- In Lean Pool: [LeanPool/C19ClockBias](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias), from the card [LeanPool/projects/c19-clock-bias.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c19-clock-bias.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/c19-clock-bias.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c19-clock-bias.yaml)
- [Lean Pool at 8288221d: LeanPool/C19ClockBias](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/C19ClockBias)
