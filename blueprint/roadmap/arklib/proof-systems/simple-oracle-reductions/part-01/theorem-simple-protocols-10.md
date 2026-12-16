---
declaration: theorem
origin: cited
lean: VanishingCheck.Univariate.zeroTest_perfectlyComplete, VanishingCheck.Univariate.zeroTest_rbrKnowledgeSoundness, VanishingCheck.Univariate.zeroTest_nonAdaptiveKnowledgeSoundnessWith
statement: formalized
---

# Quotient Zero Test Security

The quotient zero test is perfectly complete, for a domain of any size. If $|H| \leq d$ and $z$ is uniform, its verifier is nodewise round-by-round knowledge sound with error $\frac{d}{|\mathbb{F}|}$ at its single challenge, and knowledge sound with the same total error and the straight-line extractor that returns the unit witness.

## Depends on

- [Quotient Zero Test](def-quotient-zero-test.md)

## Lean

Stated as [`VanishingCheck.Univariate.zeroTest_perfectlyComplete`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/VanishingCheck.Univariate.zeroTest_perfectlyComplete), [`VanishingCheck.Univariate.zeroTest_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/VanishingCheck.Univariate.zeroTest_rbrKnowledgeSoundness), [`VanishingCheck.Univariate.zeroTest_nonAdaptiveKnowledgeSoundnessWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/VanishingCheck.Univariate.zeroTest_nonAdaptiveKnowledgeSoundnessWith); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/simple_protocols.tex, line 222](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/simple_protocols.tex#L222)
