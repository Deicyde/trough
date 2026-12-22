---
declaration: definition
origin: cited
lean: RandomEvaluation.oracleReduction
statement: formalized
---

# RandomEvaluation Oracle Reduction

Given a map $P$ from statements and oracle statements to polynomials in $\mathbb{F}[X_1, \ldots, X_m]$:

- **Input relation**: $P(x, \mathsf{o}) = 0$ as a polynomial
- **Protocol specification**: Single challenge $\tau \in \mathbb{F}^m$ from verifier to prover
- **Output relation**: $P(x, \mathsf{o})(\tau) = 0$ for the sampled point $\tau$

## Depends on

- [RandomQuery Oracle Reduction](def-randomquery-oracle-reduction.md)

## Lean

Formalized as [`RandomEvaluation.oracleReduction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/RandomEvaluation.oracleReduction).

## Sources

- [ArkLib blueprint: proof_systems/simple_protocols.tex, line 181](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/proof_systems/simple_protocols.tex#L181)
