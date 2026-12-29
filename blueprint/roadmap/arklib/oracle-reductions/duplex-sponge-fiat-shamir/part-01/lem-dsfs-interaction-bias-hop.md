---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.prEvent_nativeWordDirect_word_le_challenge
statement: formalized
---

# Decoder-bias hop

Replacing decoded uniform words by uniform verifier messages with uniform preimages in the game with the direct verifier costs at most $t\cdot\max_i\varepsilon_{\mathrm{cdc},i}+\sum_i\varepsilon_{\mathrm{cdc},i}$.

## Depends on

- [Direct verifier](lem-dsfs-interaction-direct-verifier.md)
- [Soundness budgets](def-dsfs-interaction-soundness-budget.md)

## Lean

Stated as [`Interactive.DuplexSponge.prEvent_nativeWordDirect_word_le_challenge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_nativeWordDirect_word_le_challenge); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 86](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L86)
