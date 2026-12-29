---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.saltedProtocol, Interactive.DuplexSponge.prependSaltVerifier
statement: formalized
---

# Salted verifier

The salted protocol prepends a prover message carrying a salt of $\delta$ alphabet symbols. The salted verifier ignores the salt and runs the source verifier on the rest of the transcript, so the salt enters every Fiat–Shamir verifier message key.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Interactive.DuplexSponge.saltedProtocol`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.saltedProtocol), [`Interactive.DuplexSponge.prependSaltVerifier`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prependSaltVerifier).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 24](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L24)
