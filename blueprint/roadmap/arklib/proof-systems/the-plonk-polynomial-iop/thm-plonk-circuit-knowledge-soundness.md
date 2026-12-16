---
declaration: theorem
origin: cited
lean: Plonk.relation, Plonk.plonkCircuit, Plonk.circuitRelation, Plonk.plonk_circuit_rbrKnowledgeSoundness, Plonk.plonk_circuit_extractAlong, Plonk.plonk_circuit_nonAdaptiveKnowledgeSoundnessWith
statement: formalized
---

# Plonk knowledge soundness for the circuit relation

Under the hypotheses of Theorem [Plonk completeness](thm-plonk-completeness.md), the verifier of the circuit protocol is nodewise round-by-round knowledge sound for the Plonk relation, with the errors of Theorem [Plonk knowledge soundness](thm-plonk-knowledge-soundness.md) at the three challenge nodes. Its knowledge state function satisfies the extractor equation: along every full transcript, the extractor returns the private witness decoded from the values on $H$ of the wire table in the first prover message. Consequently the verifier is knowledge sound for the Plonk relation with error $(7N-3)/|\mathbb{F}|$, where $N=\ell+n$, and the straight-line extractor that decodes the private witness from the first prover message.

## Depends on

- [Plonk knowledge soundness](thm-plonk-knowledge-soundness.md)

## Lean

Stated as [`Plonk.relation`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.relation), [`Plonk.plonkCircuit`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonkCircuit), [`Plonk.circuitRelation`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.circuitRelation), [`Plonk.plonk_circuit_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_circuit_rbrKnowledgeSoundness), [`Plonk.plonk_circuit_extractAlong`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_circuit_extractAlong), [`Plonk.plonk_circuit_nonAdaptiveKnowledgeSoundnessWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Plonk.plonk_circuit_nonAdaptiveKnowledgeSoundnessWith); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/plonk.tex, line 85](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/plonk.tex#L85)
