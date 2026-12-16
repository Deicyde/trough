---
declaration: theorem
origin: cited
lean: Plonk.plonk_rbrKnowledgeSoundness, Plonk.plonkError, Plonk.sum_plonkError_le, Plonk.plonkExtractor, Plonk.plonk_nonAdaptiveKnowledgeSoundnessWith
statement: formalized
---

# Plonk knowledge soundness

Under the hypotheses of Theorem [Plonk completeness](thm-plonk-completeness.md), the verifier is nodewise round-by-round knowledge sound for the input relation: each challenge node is charged its own error,

$$
\frac{3N-1}{|\mathbb{F}|}\ \text{at }(\beta,\gamma),\qquad
\frac{2}{|\mathbb{F}|}\ \text{at }\alpha,\qquad
\frac{4(N-1)}{|\mathbb{F}|}\ \text{at }\zeta.
$$

No challenge is sampled when the prover sends an oracle. On every path the sum of the node errors is at most $(7N-3)/|\mathbb{F}|$. Consequently the verifier is knowledge sound with error $(7N-3)/|\mathbb{F}|$ and the straight-line extractor that returns the wire table of the first prover message: for every prover and every public input, the probability that the verifier accepts but the extracted wire table is not in the input relation is at most $(7N-3)/|\mathbb{F}|$.

## Depends on

- [Plonk polynomial IOP](def-plonk-assembly.md)

## Lean

Stated as [`Plonk.plonk_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_rbrKnowledgeSoundness), [`Plonk.plonkError`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonkError), [`Plonk.sum_plonkError_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.sum_plonkError_le), [`Plonk.plonkExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonkExtractor), [`Plonk.plonk_nonAdaptiveKnowledgeSoundnessWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_nonAdaptiveKnowledgeSoundnessWith); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/plonk.tex, line 57](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/plonk.tex#L57)
