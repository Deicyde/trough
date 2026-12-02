---
declaration: definition
origin: cited
lean: Prover.runToRoundFS
statement: formalized
---

# Fiat-Shamir Prover Execution

$\mathsf{runToRoundFS}\ i\ \mathsf{stmt}\ \mathsf{prover}\ \mathsf{state}$ starts from the empty message prefix, the statement and the prover state at round $0$, and applies $\mathsf{processRoundFS}$ to rounds $0, \ldots, i - 1$. It returns the messages up to round $i$, the statement and the prover state at round $i$.

## Depends on

- [Fiat-Shamir Round Processing](def-prover-process-round-fs.md)

## Lean

Formalized as [`Prover.runToRoundFS`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.runToRoundFS).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir.tex, line 71](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/fiat_shamir.tex#L71)
