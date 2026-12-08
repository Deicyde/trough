---
declaration: definition
origin: cited
lean: ProtocolSpec.fsVerifierMessageOracle, ProtocolSpec.srVerifierMessageOracle, ProtocolSpec.MessagesUpTo
statement: formalized
---

# Fiat–Shamir Oracle Specification

For a protocol $\mathsf{pSpec}$ and statement type $\mathsf{StmtIn}$, define

$$
Q_i:=\mathsf{StmtIn}\times\mathsf{pSpec}.\mathsf{MessagesUpTo}\;i.\mathsf{val}.\mathsf{castSucc},
\qquad i:\mathsf{pSpec}.\mathsf{ChallengeIdx}.
$$

The type $\mathsf{pSpec}.\mathsf{MessagesUpTo}\;k$ contains only prover messages at protocol positions strictly before $k$. Thus $Q_i$ contains the statement and every preceding prover message, but neither verifier messages nor future prover messages. The oracle specification is

$$
\begin{aligned}
&\mathsf{fsVerifierMessageOracle}\;\mathsf{StmtIn}\;\mathsf{pSpec}:
\mathsf{OracleSpec}\!\left(\sum_{i:\mathsf{pSpec}.\mathsf{ChallengeIdx}}Q_i\right),\\
&(i,q)\longmapsto\mathsf{pSpec}.\mathsf{Challenge}\;i.
\end{aligned}
$$

The dependent index packages the verifier-message round and its query; the response has that round's verifier-message type. This specifies query and response types only. A sampled function table supplies deterministic, repeatable answers; choosing that table uniformly gives the random-oracle model. In the salted construction, oracle queries use $(\mathbb{x},\tau)$, while the original statement remains $\mathbb{x}$.

## Depends on

- [Protocol Specification Components](../definitions/part-01/def-protocol-spec-components.md)
- [Protocol Transcript](../definitions/part-01/def-transcript.md)

## Lean

Formalized as [`ProtocolSpec.fsVerifierMessageOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.fsVerifierMessageOracle), [`ProtocolSpec.srVerifierMessageOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.srVerifierMessageOracle), [`ProtocolSpec.MessagesUpTo`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.MessagesUpTo).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir.tex, line 30](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir.tex#L30)
