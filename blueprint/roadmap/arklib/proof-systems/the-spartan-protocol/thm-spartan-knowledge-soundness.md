---
declaration: theorem
origin: cited
lean: Spartan.spartanStraightLineExtractor, Spartan.spartan_nonAdaptiveKnowledgeSoundness, Interactive.OracleVerifier.nonAdaptiveKnowledgeSoundnessWith_of_rbrKnowledgeSoundnessUsing
statement: formalized
---

# Knowledge soundness

Under the assumptions of Theorem [Round-by-round soundness and knowledge soundness](thm-spartan-rbr.md), the Spartan verifier is knowledge sound for the R1CS relation with error $(4\ell_m + 2\ell_n + 1)/q$. The knowledge-soundness game draws a fresh uniform challenge at every challenge node. After the verifier accepts, an output decoder reads an output witness from the prover's output. The game calls the extractor only when the decoder returns one. The straight-line extractor draws no coins and, whenever the game calls it, returns the witness table that the prover sends in the first message. The output relation relates every output to every output witness, and the statement holds for every output decoder: for every prover, the runs in which the verifier accepts, the decoder returns an output witness and the first-message table does not satisfy the R1CS instance have probability at most the error. A decoder that returns an output witness on every accepted run gives the bound on every accepting run whose first-message table does not satisfy the instance. The proof applies the interaction-layer theorem `Interactive.OracleVerifier.nonAdaptiveKnowledgeSoundnessWith_of_rbrKnowledgeSoundnessUsing` to the knowledge state function of Theorem [Round-by-round soundness and knowledge soundness](thm-spartan-rbr.md), whose extractor returns this witness table, and bounds the path sums as in Theorem [Soundness](thm-spartan-nonadaptivesoundness.md).

## Depends on

- [Round-by-round soundness and knowledge soundness](thm-spartan-rbr.md)

## Lean

Stated as [`Spartan.spartanStraightLineExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartanStraightLineExtractor), [`Spartan.spartan_nonAdaptiveKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_nonAdaptiveKnowledgeSoundness), [`Interactive.OracleVerifier.nonAdaptiveKnowledgeSoundnessWith_of_rbrKnowledgeSoundnessUsing`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.OracleVerifier.nonAdaptiveKnowledgeSoundnessWith_of_rbrKnowledgeSoundnessUsing); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/spartan.tex, line 144](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/spartan.tex#L144)
