---
declaration: definition
origin: cited
lean: Extractor.Straightline.liftContext
statement: formalized
---

# Straightline Extractor Lifting

The lifted extractor runs the inner extractor on the projected statement and output witness and lifts the result with the inverse witness lens, using a default inner witness when the inner extractor fails.

## Depends on

- [Straightline Extractor](../../definitions/part-02/def-straightline-extractor.md)
- [Extractor Lens](def-extractor-lens.md)

## Lean

Formalized as [`Extractor.Straightline.liftContext`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Extractor.Straightline.liftContext).

## Sources

- [ArkLib blueprint: oracle_reductions/composition.tex, line 463](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/composition.tex#L463)
