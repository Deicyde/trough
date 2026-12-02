---
declaration: definition
origin: cited
lean: ProtocolSpec.srVerifierMessageOracle, ProtocolSpec.fsVerifierMessageOracle
statement: formalized
---

# Challenge Oracle Specification

The challenge oracle specification is

$$
\mathsf{srVerifierMessageOracle}\ \mathsf{StmtIn}\ \mathsf{pSpec} : \mathsf{OracleSpec}\ \big((i : \mathsf{pSpec}.\mathsf{ChallengeIdx}) \times (\mathsf{StmtIn} \times \mathsf{pSpec}.\mathsf{MessagesUpTo}\ i.\mathsf{val}.\mathsf{castSucc})\big),
$$

which answers the query $\langle i, (x, m) \rangle$ with a value of type $\mathsf{pSpec}.\mathsf{Challenge}\ i$. The index type pairs a challenge round with a query of the interface of [Challenge Oracle Interface](def-fiat-shamir-challenge-oracle-interface.md). The name $\mathsf{fsVerifierMessageOracle}$ is an alias.

## Depends on

- [Challenge Oracle Interface](def-fiat-shamir-challenge-oracle-interface.md)

## Lean

Formalized as [`ProtocolSpec.srVerifierMessageOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.srVerifierMessageOracle), [`ProtocolSpec.fsVerifierMessageOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.fsVerifierMessageOracle).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir.tex, line 35](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/fiat_shamir.tex#L35)
