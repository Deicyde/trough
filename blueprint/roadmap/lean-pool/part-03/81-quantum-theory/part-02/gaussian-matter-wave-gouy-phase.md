---
declaration: theorem
origin: cited
lean: Gouy.native_gouy_limit, Gouy.certified_window_angle, Gouy.explicit_one_axis_tick, Gouy.explicit_two_axis_tick, Gouy.tauGaussianRepresentative_existsUnique, Gouy.native_gouy_to_tauceti_center, Gouy.native_gouy_to_tauceti_angle, Gouy.native_tauceti_one_spreading_witness
statement: formalized
proof: formalized
---

# Gouy phase of a freely diffracting Gaussian wave packet

> A fixed free cubic-lattice Gaussian packet has a certified principal-phase error throughout a window of exact centered updates. The one-axis and two-axis preparations resolve the Gaussian Gouy phase at the same explicit tick. The native one-axis centered amplitude and phase also approach the unique continuous representative of the independent Tau Ceti L2 Gaussian Schrodinger evolution at dimensionless spreading time 4\*c\*T in (0,1]. General propagator convergence remains open.

*Quoted from the card [LeanPool/projects/gaussian-matter-wave-gouy-phase.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gaussian-matter-wave-gouy-phase.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Gouy.native_gouy_limit`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/Convergence.html#Gouy.native_gouy_limit) (theorem; a main declaration), declared in [LeanPool/C19Gouy/Convergence.lean, line 173](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/Convergence.lean#L173): “The exact native Gaussian readout converges with integer tick timing.”
- [`Gouy.certified_window_angle`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/Witness.html#Gouy.certified_window_angle) (theorem; a main declaration), declared in [LeanPool/C19Gouy/Witness.lean, line 59](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/Witness.lean#L59): “One fixed orbit has uniform phase and nonvanishing amplitude through every certified tick.”
- [`Gouy.explicit_one_axis_tick`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/Witness.html#Gouy.explicit_one_axis_tick) (theorem; a main declaration), declared in [LeanPool/C19Gouy/Witness.lean, line 83](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/Witness.lean#L83): “The one-axis endpoint resolves minus pi over eight.”
- [`Gouy.explicit_two_axis_tick`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/Witness.html#Gouy.explicit_two_axis_tick) (theorem; a main declaration), declared in [LeanPool/C19Gouy/Witness.lean, line 96](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/Witness.lean#L96): “The two-axis endpoint resolves minus pi over four.”
- [`Gouy.tauGaussianRepresentative_existsUnique`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/TauCetiBridge.html#Gouy.tauGaussianRepresentative_existsUnique) (theorem; a main declaration), declared in [LeanPool/C19Gouy/TauCetiBridge.lean, line 65](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/TauCetiBridge.lean#L65): “The actual independent Gaussian evolution has a unique continuous representative.”
- [`Gouy.native_gouy_to_tauceti_center`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/TauCetiBridge.html#Gouy.native_gouy_to_tauceti_center) (theorem; a main declaration), declared in [LeanPool/C19Gouy/TauCetiBridge.lean, line 116](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/TauCetiBridge.lean#L116): “Native normalized Gaussian center converges to the independent propagator center.”
- [`Gouy.native_gouy_to_tauceti_angle`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/TauCetiBridge.html#Gouy.native_gouy_to_tauceti_angle) (theorem; a main declaration), declared in [LeanPool/C19Gouy/TauCetiBridge.lean, line 135](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/TauCetiBridge.lean#L135): “The principal phase matches the actual independent Gaussian representative.”
- [`Gouy.native_tauceti_one_spreading_witness`](https://leanpool.github.io/lean-pool/LeanPool/C19Gouy/TauCetiBridge.html#Gouy.native_tauceti_one_spreading_witness) (theorem; a main declaration), declared in [LeanPool/C19Gouy/TauCetiBridge.lean, line 151](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy/TauCetiBridge.lean#L151): “At one spreading time a nonzero native integer-tick witness approaches the independent center.”

## Project

- Authors: G. D. Partin.
- Source: *LeanGouyDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanGouyDerivation](https://github.com/gpartin/LeanGouyDerivation), at commit [c3575d0d](https://github.com/gpartin/LeanGouyDerivation/tree/c3575d0d4851de013b227e7c23e6bcc2e58c912f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81Q05, 39A14.
- In Lean Pool: [LeanPool/C19Gouy](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy), from the card [LeanPool/projects/gaussian-matter-wave-gouy-phase.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gaussian-matter-wave-gouy-phase.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/gaussian-matter-wave-gouy-phase.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/gaussian-matter-wave-gouy-phase.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Gouy](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Gouy)
