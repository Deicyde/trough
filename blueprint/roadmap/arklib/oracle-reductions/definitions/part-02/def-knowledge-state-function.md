---
declaration: definition
origin: cited
lean: Verifier.KnowledgeStateFunction
statement: formalized
---

# Knowledge State Function

A **knowledge state function** for a verifier, with respect to input relation $\mathcal{R}_{\mathrm{in}}$, output relation $\mathcal{R}_{\mathrm{out}}$, and intermediate witness types, extends the basic state function to track witness validity throughout the protocol execution. This is used to define round-by-round knowledge soundness.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Verifier.KnowledgeStateFunction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.KnowledgeStateFunction).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 761](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/defs.tex#L761)
