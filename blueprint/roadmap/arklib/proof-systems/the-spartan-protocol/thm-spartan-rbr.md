---
declaration: theorem
origin: cited
lean: Spartan.spartanError, Spartan.spartan_rbrSoundness, Spartan.spartanExtract, Spartan.spartan_extractAlong, Spartan.spartan_rbrKnowledgeSoundness
statement: formalized
---

# Round-by-round soundness and knowledge soundness

Let $\mathbb{F}$ be a finite field and let the verifier sample its challenges uniformly. Then the Spartan verifier is round-by-round sound for the instances that have no satisfying witness, and round-by-round knowledge sound for the R1CS relation, with each challenge charged the error of its stage listed in Definition [Spartan PIOP](def-spartan-reduction.md). The extractor reads the witness table from the first message.

## Depends on

- [Spartan PIOP](def-spartan-reduction.md)
- [Interaction-layer sum-check security](../the-sum-check-protocol/thm-sumcheck-interaction.md)

## Lean

Stated as [`Spartan.spartanError`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartanError), [`Spartan.spartan_rbrSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_rbrSoundness), [`Spartan.spartanExtract`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartanExtract), [`Spartan.spartan_extractAlong`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_extractAlong), [`Spartan.spartan_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_rbrKnowledgeSoundness); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/spartan.tex, line 112](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/spartan.tex#L112)
