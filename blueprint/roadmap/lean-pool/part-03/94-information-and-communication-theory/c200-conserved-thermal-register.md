---
declaration: theorem
origin: cited
lean: C200.RegistrySurface.native_off_half_capacity_and_deficit, C200.P6.Public.metered_storage_and_three_tasks
statement: formalized
proof: formalized
---

# Reading a conserved thermal register

> Two results for the original thermal register in the v1 manuscript. The first gives off-half full-charge capacity and entropy bounds. The second gives metered subcapacity storage and physical readout with finite binary calibration names, together with native operating quantities and ideal decision comparisons.

*Quoted from the card [LeanPool/projects/c200-conserved-thermal-register.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c200-conserved-thermal-register.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C200.RegistrySurface.native_off_half_capacity_and_deficit`](https://leanpool.github.io/lean-pool/LeanPool/ConservedThermalRegister/EntropyDeficit.html#C200.RegistrySurface.native_off_half_capacity_and_deficit) (theorem; a main declaration), declared in [LeanPool/ConservedThermalRegister/EntropyDeficit.lean, line 22](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConservedThermalRegister/EntropyDeficit.lean#L22): “For every real offset outside the half-integers and every positive temperature, the full-charge capacity of the original dyadic register is positive. The base-2 entropy of the pushforward of the untruncated integer Gaussian product law under the original charge is at most d(1−ε) for some ε > 0 and every sufficiently large depth d. The offset and temperature are arbitrary reals.” Its source, as the card gives it: “[v1 §2 and Appendix C\](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/entropy-deficit/paper/C200_Reading_a_conserved_thermal_register_v1.pdf\#page=13) · [Lean statement\](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/entropy-deficit/src/Solution.lean\#L50) · [Native coverage\](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/entropy-deficit/paper/NATIVE_COVERAGE_20261209.md)”
- [`C200.P6.Public.metered_storage_and_three_tasks`](https://leanpool.github.io/lean-pool/LeanPool/ConservedThermalRegister/StorageReadout.html#C200.P6.Public.metered_storage_and_three_tasks) (theorem; a main declaration), declared in [LeanPool/ConservedThermalRegister/StorageReadout.lean, line 67](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConservedThermalRegister/StorageReadout.lean#L67): “Given fixed finite binary tape programs for the real offset and positive temperature that halt within a polynomial in the requested precision b and return dyadic approximations within 2⁻ᵇ of their parameters, at any fixed positive rate strictly below full-charge capacity the generated code attains maximal physical message error exponentially small in register depth. Code constants and a polynomial budget for setup, writing and reading are fixed before the depth tends to infinity. The experiment uses the literal generated table, writer, fused reader and marked non-resetting counter. The same statement gives sparse elapsed-time bounds at inverse-polynomial intensity, closed-hold bounds, the expected number of extra attempts, and the finite and logarithmic whole-origin and optimum uncoded-command comparisons in the ideal experiment.” Its source, as the card gives it: “[v1 §§1–3, 5, 7 and Appendix A\](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/storage-readout/paper/C200_Reading_a_conserved_thermal_register_v1.pdf) · [Lean statement\](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/storage-readout/src/Solution.lean\#L57) · [Native coverage\](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/storage-readout/paper/NATIVE_COVERAGE_20261210.md)”

## Project

- Authors: Mark Gladden, AbPh contributors.
- Source: *Reading a conserved thermal register*, [https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/entropy-deficit/paper/C200_Reading_a_conserved_thermal_register_v1.pdf](https://github.com/VanGogh7777/c200-lean/blob/d472ac323b94ff483b4236d04ccf4037bf55559d/entropy-deficit/paper/C200_Reading_a_conserved_thermal_register_v1.pdf).
- Project repository: [VanGogh7777/c200-lean](https://github.com/VanGogh7777/c200-lean), at commit [d472ac32](https://github.com/VanGogh7777/c200-lean/tree/d472ac323b94ff483b4236d04ccf4037bf55559d).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Mark Gladden directed the research and selected the claims. DOT and OpenAI Codex contributed most of the Lean proof development.”
- License: Apache-2.0.
- MSC2020: 94A17, 94B05, 60E10, 60J27.
- In Lean Pool: [LeanPool/ConservedThermalRegister](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConservedThermalRegister), from the card [LeanPool/projects/c200-conserved-thermal-register.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c200-conserved-thermal-register.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/c200-conserved-thermal-register.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/c200-conserved-thermal-register.yaml)
- [Lean Pool at 8288221d: LeanPool/ConservedThermalRegister](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConservedThermalRegister)
