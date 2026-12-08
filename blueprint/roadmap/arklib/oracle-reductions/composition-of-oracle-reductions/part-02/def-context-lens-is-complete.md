---
declaration: definition
origin: cited
lean: Context.Lens.IsComplete
statement: formalized
---

# Completeness-Preserving Context Lens

A context lens preserves completeness if projection maps the outer input relation into the inner input relation, and lifting maps every compatible pair of a valid outer input and a valid inner output into the outer output relation.

## Depends on

- [Context Lens](def-context-lens.md)

## Lean

Formalized as [`Context.Lens.IsComplete`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Context.Lens.IsComplete).

## Sources

- [ArkLib blueprint: oracle_reductions/composition.tex, line 362](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/composition.tex#L362)
