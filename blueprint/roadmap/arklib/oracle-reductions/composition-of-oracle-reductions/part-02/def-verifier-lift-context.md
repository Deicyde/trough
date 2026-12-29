---
declaration: definition
origin: cited
lean: Verifier.liftContext
statement: formalized
---

# Verifier Context Lifting

The lifted verifier runs the inner verifier on the projected input statement and lifts its output statement with the statement lens.

## Depends on

- [Type Signature of a Verifier](../../definitions/part-01/def-verifier.md)
- [Statement Lens](../part-01/def-statement-lens.md)

## Lean

Formalized as [`Verifier.liftContext`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.liftContext).

## Sources

- [ArkLib blueprint: oracle_reductions/composition.tex, line 339](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/composition.tex#L339)
