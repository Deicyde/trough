---
declaration: theorem
origin: cited
lean: Plonk.plonk_completeness, Plonk.plonk_completeness_circuit, Plonk.plonkBadEvents, Plonk.plonk_completeOutside
statement: formalized
---

# Plonk completeness

Let $\mathbb{F}$ be finite and sampleable, and let the sampler draw every challenge fresh and uniformly, with no shared state. For every public input and every wire table in the input relation, the honest run is accepted with probability at least $1-3N/|\mathbb{F}|$. An honest run can be rejected at the final check only if one of the $3N$ factors of the accumulator's denominator vanished at the permutation challenges $(\beta,\gamma)$. The same holds, with the same error, for the circuit relation below, where the honest prover first interpolates the wire table from a satisfying assignment.

## Depends on

- [Plonk polynomial IOP](def-plonk-assembly.md)

## Lean

Stated as [`Plonk.plonk_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_completeness), [`Plonk.plonk_completeness_circuit`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_completeness_circuit), [`Plonk.plonkBadEvents`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonkBadEvents), [`Plonk.plonk_completeOutside`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_completeOutside); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/plonk.tex, line 43](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/plonk.tex#L43)
