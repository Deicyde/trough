---
declaration: definition
origin: cited
lean: ProtocolSpec.append
statement: formalized
---

# Protocol Specification Append

Given two protocol specifications $\mathsf{pSpec}_1 : \mathsf{ProtocolSpec}\ m$ and $\mathsf{pSpec}_2 : \mathsf{ProtocolSpec}\ n$, their sequential composition is:

$$
\mathsf{pSpec}_1 \mathrel{++_\mathsf{p}} \mathsf{pSpec}_2 : \mathsf{ProtocolSpec}\ (m + n)
$$

## Depends on

- [Protocol Specification](../../definitions/part-01/def-protocol-spec.md)

## Lean

Formalized as [`ProtocolSpec.append`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.append).

## Sources

- [ArkLib blueprint: oracle_reductions/composition.tex, line 14](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/composition.tex#L14)
