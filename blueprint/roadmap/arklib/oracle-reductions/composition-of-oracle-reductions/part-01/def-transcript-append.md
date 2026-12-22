---
declaration: definition
origin: cited
lean: ProtocolSpec.FullTranscript.append
statement: formalized
---

# Full Transcript Append

Given full transcripts $T_1 : \mathsf{FullTranscript}\ \mathsf{pSpec}_1$ and $T_2 : \mathsf{FullTranscript}\ \mathsf{pSpec}_2$, their sequential composition is:

$$
T_1 \mathrel{++_\mathsf{t}} T_2 : \mathsf{FullTranscript}\ (\mathsf{pSpec}_1 \mathrel{++_\mathsf{p}} \mathsf{pSpec}_2)
$$

## Depends on

- [Protocol Transcript](../../definitions/part-01/def-transcript.md)

## Lean

Formalized as [`ProtocolSpec.FullTranscript.append`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.FullTranscript.append).

## Sources

- [ArkLib blueprint: oracle_reductions/composition.tex, line 23](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/composition.tex#L23)
