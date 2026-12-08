---
declaration: definition
origin: cited
lean: Verifier.run
statement: formalized
---

# Verifier Execution

The execution of a verifier is simply the application of its verification function:

$$
\mathsf{Verifier}.\mathsf{run}(\mathsf{stmt}, \mathsf{transcript}) := \mathsf{verifier}.\mathsf{verify}(\mathsf{stmt}, \mathsf{transcript})
$$

This takes the input statement and full transcript, and returns the output statement, or rejects, via an optional oracle computation.

## Depends on

- [Type Signature of a Verifier](def-verifier.md)

## Lean

Formalized as [`Verifier.run`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.run).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 469](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/defs.tex#L469)
