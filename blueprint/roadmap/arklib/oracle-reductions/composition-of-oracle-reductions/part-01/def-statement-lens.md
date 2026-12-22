---
declaration: definition
origin: cited
lean: Statement.Lens
statement: formalized
---

# Statement Lens

A statement lens between outer context types $(\mathsf{StmtIn}_{\mathsf{outer}}, \mathsf{StmtOut}_{\mathsf{outer}})$ and inner context types $(\mathsf{StmtIn}_{\mathsf{inner}}, \mathsf{StmtOut}_{\mathsf{inner}})$ consists of:

- $\mathsf{projStmt} : \mathsf{StmtIn}_{\mathsf{outer}} \to \mathsf{StmtIn}_{\mathsf{inner}}$ (projection to inner context)
- $\mathsf{liftStmt} : \mathsf{StmtIn}_{\mathsf{outer}} \to \mathsf{StmtOut}_{\mathsf{inner}} \to \mathsf{StmtOut}_{\mathsf{outer}}$ (lifting back to outer context)

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Statement.Lens`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Statement.Lens).

## Sources

- [ArkLib blueprint: oracle_reductions/composition.tex, line 264](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/composition.tex#L264)
