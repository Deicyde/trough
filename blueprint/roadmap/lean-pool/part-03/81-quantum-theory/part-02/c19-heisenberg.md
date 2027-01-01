---
declaration: theorem
origin: cited
lean: C19Heisenberg.unique_gain, C19Heisenberg.four_component, C19Heisenberg.optimal, C19Heisenberg.dirac_sharp
statement: formalized
proof: formalized
---

# Sharp long-wave uncertainty on the C19 lattice

> The native phase-current identity, invariance under constant field offsets, and unit-ramp calibration determine the complex momentum operator and fix the current gain at 12 on the infinite C19 lattice. A centered commutator estimate gives a state-dependent uncertainty inequality for four-component fields. Weighted binomial envelopes applied to the spectral rest spinor give actual spread products converging to one half. The result concerns a spatial observable at one instant and assumes no probability postulate.

*Quoted from the card [LeanPool/projects/c19-heisenberg.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-heisenberg.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Heisenberg.unique_gain`](https://leanpool.github.io/lean-pool/LeanPool/C19Heisenberg/Readout.html#C19Heisenberg.unique_gain) (theorem; a main declaration), declared in [LeanPool/C19Heisenberg/Readout.lean, line 327](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Heisenberg/Readout.lean#L327): “A unit phase ramp, invariance under constant offsets and the native current law determine both the conversion factor and the readout.”
- [`C19Heisenberg.four_component`](https://leanpool.github.io/lean-pool/LeanPool/C19Heisenberg/Spin.html#C19Heisenberg.four_component) (theorem; a main declaration), declared in [LeanPool/C19Heisenberg/Spin.lean, line 101](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Heisenberg/Spin.lean#L101): “A nonzero four-component field with finite support, including its halo in the window, obeys the corrected uncertainty bound with one common normalization.”
- [`C19Heisenberg.optimal`](https://leanpool.github.io/lean-pool/LeanPool/C19Heisenberg/Optimal.html#C19Heisenberg.optimal) (theorem; a main declaration), declared in [LeanPool/C19Heisenberg/Optimal.lean, line 371](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Heisenberg/Optimal.lean#L371): “One half is the greatest asymptotic lower bound for normalized scalar packets whose squared neighbor differences tend to zero.”
- [`C19Heisenberg.dirac_sharp`](https://leanpool.github.io/lean-pool/LeanPool/C19Heisenberg/Spin.html#C19Heisenberg.dirac_sharp) (theorem; a main declaration), declared in [LeanPool/C19Heisenberg/Spin.lean, line 215](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Heisenberg/Spin.lean#L215): “For any nonzero polarization of the free rest mode, the finite bound and actual product both tend to one half on widening binomial envelopes.”

## Project

- Authors: G. D. Partin.
- Source: *LeanHeisenbergDerivation* by G. D. Partin.
- Project repository: [gpartin/leanheisenbergderivation](https://github.com/gpartin/leanheisenbergderivation), at commit [9bdcee18](https://github.com/gpartin/leanheisenbergderivation/tree/9bdcee18bf3d11e533caaf3e474da397fd340e1f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81P15, 39A14.
- In Lean Pool: [LeanPool/C19Heisenberg](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Heisenberg), from the card [LeanPool/projects/c19-heisenberg.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-heisenberg.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-heisenberg.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-heisenberg.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Heisenberg](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Heisenberg)
