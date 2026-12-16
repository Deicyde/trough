---
declaration: theorem
origin: cited
lean: Interactive.Verifier.srSoundness_of_rbrSoundness, Interactive.Verifier.srSoundness_of_rbrSoundness_uniform, Interactive.srError_le_uniform
statement: formalized
proof: formalized
---

# Round-by-Round Soundness Implies State-Restoration Soundness

Suppose the verifier is round-by-round sound with error $\epsilon_c$ at each challenge node $c$, under uniform challenges, for an input language and an output language. Consider an adversary that makes at most $Q$ challenge-oracle queries, counted as in [State-Restoration Experiment](def-sr-experiment.md). The probability that it selects an input outside the input language and the verifier accepts with an output in the output language is at most

$$
Q \cdot \sup_c \epsilon_c + \sup_{\text{paths } p} \sum_{c \text{ on } p} \epsilon_c .
$$

If every node error is at most $e$ and every path meets at most $k$ challenge nodes, the error is at most $(Q + k) \cdot e$.

## Depends on

- [State-Restoration Soundness and Knowledge Soundness](def-interaction-sr-notions.md)

## Proof

Suppose the input is outside the input language and the verifier accepts the completed transcript with an output in the output language. The round-by-round state is false at the root, because a true root state puts the input in the language. It is true at the leaf, because at a false leaf state the verifier cannot accept with an output in the output language. Prover messages keep a false state false. The completed path therefore contains a challenge at which the state flips from false to true. The key of that challenge depends only on the input and the earlier prover messages, and the earlier challenges come from earlier keys. Resampling its answer therefore leaves the state before it unchanged. The resampled answer is bad with probability at most the node error. Charge each challenge-oracle query the error of its node: the adversary's at most $Q$ queries cost at most $Q \cdot \sup_c \epsilon_c$, and completion queries each challenge node of the selected path once, costing at most the path sum.

## Lean

Formalized as [`Interactive.Verifier.srSoundness_of_rbrSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srSoundness_of_rbrSoundness), [`Interactive.Verifier.srSoundness_of_rbrSoundness_uniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srSoundness_of_rbrSoundness_uniform), [`Interactive.srError_le_uniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.srError_le_uniform).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1124](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L1124)
