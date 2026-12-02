---
declaration: definition
origin: cited
lean: Prover.run
statement: formalized
---

# Complete Prover Execution

The complete execution of a prover is defined as:

$$
\mathsf{Prover}.\mathsf{run}(\mathsf{stmt}, \mathsf{wit}) := \mathsf{do} \; \{
$$

$$
\quad \langle \mathsf{transcript}, \mathsf{state} \rangle \leftarrow \mathsf{prover}.\mathsf{runToRound}(\mathsf{Fin}.\mathsf{last}(n), \mathsf{stmt}, \mathsf{wit})
$$

$$
\quad \langle \mathsf{stmtOut}, \mathsf{witOut} \rangle \leftarrow \mathsf{prover}.\mathsf{output}(\mathsf{state})
$$

$$
\quad \mathsf{return} \; \langle \mathsf{transcript}, \mathsf{stmtOut}, \mathsf{witOut} \rangle
$$

$$
\}
$$

Returns the complete transcript, the output statement and the output witness, as an oracle computation that may also query the challenge oracle.

## Depends on

- [Type Signature of a Prover](def-prover.md)
- [Prover Execution to Round](def-prover-run-to-round.md)

## Lean

Formalized as [`Prover.run`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Prover.run).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 452](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L452)
