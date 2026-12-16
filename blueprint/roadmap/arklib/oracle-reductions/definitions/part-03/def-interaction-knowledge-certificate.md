---
declaration: definition
origin: cited
lean: Interactive.KnowledgeStateFunction, Interactive.KnowledgeStateFunction.LocallyBounded, Interactive.KnowledgeStateFunction.LocallyBoundedPrefixDraw, Interactive.rbrKnowledgeSoundness, Interactive.MeasuredKnowledgeStateFunction
statement: formalized
---

# Round-by-Round Knowledge Certificate in the Interaction Layer

For an input $z$, an **interaction-layer round-by-round extractor** assigns to each transcript prefix a knowledge state (a witness type with a validity predicate) and a named map that transports a later witness one step backward. A prefix records the earlier challenge values; a challenge node does not. Only the error is indexed by challenge nodes. It is *prover preserving* if prover messages cannot make an invalid witness valid under these maps. It is *locally bounded* with error $\epsilon_c$ at challenge node $c$ if, at every authored transcript prefix ending at $c$, including prefixes of probability zero in an honest run, the probability over the fresh uniform challenge that some later witness is valid while its backward image is invalid is at most $\epsilon_c$. A *knowledge certificate* bundles such an extractor with these two properties; a *measured* certificate adds a budgeted program for each extraction stage.

## Depends on

- [State-Restoration Experiment](def-sr-experiment.md)

## Lean

Formalized as [`Interactive.KnowledgeStateFunction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.KnowledgeStateFunction), [`Interactive.KnowledgeStateFunction.LocallyBounded`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.KnowledgeStateFunction.LocallyBounded), [`Interactive.KnowledgeStateFunction.LocallyBoundedPrefixDraw`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.KnowledgeStateFunction.LocallyBoundedPrefixDraw), [`Interactive.rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.rbrKnowledgeSoundness), [`Interactive.MeasuredKnowledgeStateFunction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.MeasuredKnowledgeStateFunction).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1101](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L1101)
