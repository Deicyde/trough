---
declaration: definition
origin: cited
lean: Interactive.Verifier.srModel, Interactive.Verifier.srSoundness, Interactive.SRExtractor, Interactive.Verifier.srKnowledgeSoundnessWith, Interactive.Verifier.srKnowledgeSoundness
statement: formalized
---

# State-Restoration Soundness and Knowledge Soundness

A verifier has **state-restoration soundness** error $\epsilon$ against adversaries with budget $Q$, for an input language and an output language, if for every such adversary the probability that it selects an input outside the input language and the verifier accepts with an output in the output language is at most $\epsilon$.

The adversary's output carries a payload. An optional **payload reader** reads a decoded output witness from the payload, the accepted output and the completed view, and a map `readWitness` converts a decoded witness into the extractor's input type. A **state-restoration extractor** is straight line: it receives the input statement, the selected path, the completed view, the converted witness and both public query logs, and it may draw private coins and query the world and the challenge oracle, sharing their state with the game. A verifier has **state-restoration knowledge soundness** error $\epsilon$ at budget $Q$ if some extractor works for every adversary with budget $Q$: extraction does not change the joint distribution of the input and the outcome, and the following event has probability at most $\epsilon$. The verifier accepts an output that, with the decoded witness, lies in the output relation, and extraction fails: the extractor returns no witness, or returns a witness whose pair with the input is not in the input relation.

The definition places no time bound on the extractor and allows a different extractor at each budget. In ([Chiesa and Yogev 2024](https://snargsbook.org/), Definition 13.2.3), one time-bounded probabilistic extractor works for all salt sizes, instance bounds, budgets and deterministic provers. It receives the instance, the prover messages, the salts, the verifier messages and the move-response trace.

## Depends on

- [State-Restoration Experiment](def-sr-experiment.md)

## Lean

Formalized as [`Interactive.Verifier.srModel`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srModel), [`Interactive.Verifier.srSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srSoundness), [`Interactive.SRExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.SRExtractor), [`Interactive.Verifier.srKnowledgeSoundnessWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srKnowledgeSoundnessWith), [`Interactive.Verifier.srKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srKnowledgeSoundness).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1068](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L1068)
