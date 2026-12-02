---
declaration: definition
origin: cited
lean: Verifier.soundness
statement: formalized
---

# Soundness

A reduction satisfies **soundness** with error $\epsilon \geq 0$ and with respect to input language $\mathcal{L}_{\mathrm{in}} \subseteq \text{Statement}_{\text{in}}$ and output language $\mathcal{L}_{\mathrm{out}} \subseteq \text{Statement}_{\text{out}}$ if:

- for all (malicious) provers with arbitrary types for witness types,
- for all arbitrary input witness,
- for all input statement $\mathbb{x}_{\text{in}} \notin \mathcal{L}_{\mathrm{in}}$,

the execution between the prover and the honest verifier will result in an output statement $\mathbb{x}_{\text{out}} \in \mathcal{L}_{\mathrm{out}}$ with probability at most $\epsilon$.

## Depends on

- [Type Signature of a Verifier](../part-01/def-verifier.md)
- [Complete Prover Execution](../part-01/def-prover-run.md)

## Lean

Formalized as [`Verifier.soundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.soundness).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 669](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L669)
