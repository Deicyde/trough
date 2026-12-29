---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.StaticCodec, Interactive.DuplexSponge.StaticCodec.toCodec, Interactive.DuplexSponge.StaticCodec.ChallengesAligned, Interactive.DuplexSponge.StaticCodec.challengesAligned_of_nondegenerateRounds
statement: formalized
---

# Static codec and rate alignment

A static codec fixes, at every position of a static schedule, an encoded length and an injective encoder (for prover messages) or a surjective decoder (for verifier messages), independently of the earlier messages. Its verifier messages are rate-aligned when every verifier message starts at a full squeeze cursor. It is the first verifier message, or a prover message of positive encoded length precedes it since the previous verifier message. On schedules whose message types are inhabited, rate alignment follows from alternation of the parties and positive message lengths.

## Depends on

- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](def-dsfs-interaction-compiler.md)

## Lean

Formalized as [`Interactive.DuplexSponge.StaticCodec`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.StaticCodec), [`Interactive.DuplexSponge.StaticCodec.toCodec`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.StaticCodec.toCodec), [`Interactive.DuplexSponge.StaticCodec.ChallengesAligned`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.StaticCodec.ChallengesAligned), [`Interactive.DuplexSponge.StaticCodec.challengesAligned_of_nondegenerateRounds`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.StaticCodec.challengesAligned_of_nondegenerateRounds).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 9](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L9)
