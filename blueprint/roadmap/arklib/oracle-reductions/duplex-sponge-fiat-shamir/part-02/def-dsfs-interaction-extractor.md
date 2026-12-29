---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.d2sExtractor, Interactive.DuplexSponge.TraceTransform.d2sTrace, Interactive.DuplexSponge.saltedDecoder
statement: formalized
---

# DSFS extractor

Given a straight-line extractor $E$ of the salted Fiat–Shamir verifier, run D2STrace on the tagged prover and verifier query logs. BackTrack recovers verifier-message keys from the observed sponge calls. LookAhead retains the observed rate blocks for each key and samples the missing word units with private coins. The DSFS extractor runs $E$ with the resulting Fiat–Shamir logs and cached replies, sampling a fresh uniform reply for a missing key. It returns no witness if trace translation fails and makes no public sponge query. The induced salted output decoder reads the same proof, output and verdict.

## Depends on

- [Translated prover](../part-01/lem-dsfs-interaction-translated-prover.md)
- [Salted verifier](../part-01/def-dsfs-interaction-salted-verifier.md)

## Lean

Formalized as [`Interactive.DuplexSponge.d2sExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.d2sExtractor), [`Interactive.DuplexSponge.TraceTransform.d2sTrace`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.TraceTransform.d2sTrace), [`Interactive.DuplexSponge.saltedDecoder`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.saltedDecoder).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 228](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L228)
