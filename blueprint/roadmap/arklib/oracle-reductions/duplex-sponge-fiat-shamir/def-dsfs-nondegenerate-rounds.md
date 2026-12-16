---
declaration: definition
origin: cited
lean: DuplexSpongeFS.NondegenerateRounds
statement: formalized
---

# Nondegenerate rounds

A round schedule with codec lengths has ***nondegenerate rounds*** if every encoded prover message has positive length and no two consecutive messages are verifier messages. Either party may send the first or the last message, and consecutive prover messages are allowed. ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 4.3) uses prover–verifier message pairs. Lean's protocol interface allows arbitrary schedules, so the quantitative completeness theorem states these conditions explicitly. A zero-length prover message would leave the sponge unchanged, and consecutive verifier messages would share one squeeze stream. The two conditions exclude both cases, so a nonempty absorption precedes every verifier message after the first round. The proof uses positive length only for a prover message immediately before a verifier message, so requiring it of every prover message is a deliberately conservative condition.

## Depends on

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)

## Lean

Formalized as [`DuplexSpongeFS.NondegenerateRounds`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSpongeFS.NondegenerateRounds).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 48](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/dsfs/transformation.tex#L48)
