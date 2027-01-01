---
declaration: theorem
origin: cited
lean: C19SpeedLimit.no_native_orthogonality_before_four, C19SpeedLimit.four_tick_native_witness, C19SpeedLimit.native_packet_angle, C19SpeedLimit.fixed_tick_pair_zero_iff
statement: formalized
proof: formalized
---

# The four-tick Mandelstam–Tamm limit on a periodic lattice

> The centered linearization of a reciprocal two-field cubic-lattice update induces a finite Fourier phase generator. Parseval identifies its overlap with the native spatial matter overlap. Under the uniform stability bound h > 0 and 425 h² < 4, no normalized positive-frequency transverse tangent packet reaches zero overlap in fewer than four ticks. An explicit spectral-edge pair reaches the limit at four ticks for an analytically selected stable step. Under the same uniform stability bound, the formalization also proves the angle bound at every tick for normalized positive-frequency transverse tangent packets, and separately proves a fixed-step two-mode resonance law.

*Quoted from the card [LeanPool/projects/periodic-quantum-speed-limit.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/periodic-quantum-speed-limit.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19SpeedLimit.no_native_orthogonality_before_four`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumSpeedLimit/Earliest.html#C19SpeedLimit.no_native_orthogonality_before_four) (theorem; a main declaration), declared in [LeanPool/C19QuantumSpeedLimit/Earliest.lean, line 70](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumSpeedLimit/Earliest.lean#L70): “Under the uniform stability bound h > 0 and 425 h² < 4, the initial and evolved matter fields of a normalized positive-frequency transverse tangent packet have nonzero spatial overlap at each tick less than four.”
- [`C19SpeedLimit.four_tick_native_witness`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumSpeedLimit/Earliest.html#C19SpeedLimit.four_tick_native_witness) (theorem; a main declaration), declared in [LeanPool/C19QuantumSpeedLimit/Earliest.lean, line 182](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumSpeedLimit/Earliest.lean#L182): “A normalized spectral-edge pair reaches zero matter overlap for the first time at four ticks at a strictly stable step, where it attains equality in the frequency-variance bound.”
- [`C19SpeedLimit.native_packet_angle`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumSpeedLimit/Fidelity.html#C19SpeedLimit.native_packet_angle) (theorem; a main declaration), declared in [LeanPool/C19QuantumSpeedLimit/Fidelity.lean, line 172](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumSpeedLimit/Fidelity.lean#L172): “Under the uniform stability bound h > 0 and 425 h^2 < 4, for a normalized positive-frequency transverse tangent packet, the arccosine of the magnitude of the native matter overlap is bounded above by elapsed coordinate time times the standard deviation of the centered phase frequencies at every tick.”
- [`C19SpeedLimit.fixed_tick_pair_zero_iff`](https://leanpool.github.io/lean-pool/LeanPool/C19QuantumSpeedLimit/Resonance.html#C19SpeedLimit.fixed_tick_pair_zero_iff) (theorem; a main declaration), declared in [LeanPool/C19QuantumSpeedLimit/Resonance.lean, line 93](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumSpeedLimit/Resonance.lean#L93): “At a fixed step, a normalized two-mode superposition has zero overlap exactly for equal weights and an odd half-turn of relative phase.”

## Project

- Authors: G. D. Partin.
- Source: *LeanQuantumSpeedLimitDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanQuantumSpeedLimitDerivation](https://github.com/gpartin/LeanQuantumSpeedLimitDerivation), at commit [b1d48f21](https://github.com/gpartin/LeanQuantumSpeedLimitDerivation/tree/b1d48f215dc5f649bb2c41dc993bbb6c33948c09).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81Q05, 39A14.
- In Lean Pool: [LeanPool/C19QuantumSpeedLimit](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumSpeedLimit), from the card [LeanPool/projects/periodic-quantum-speed-limit.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/periodic-quantum-speed-limit.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/periodic-quantum-speed-limit.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/periodic-quantum-speed-limit.yaml)
- [Lean Pool at e17b2049: LeanPool/C19QuantumSpeedLimit](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19QuantumSpeedLimit)
