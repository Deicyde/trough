---
declaration: theorem
origin: cited
lean: Interactive.StateRestoration.stateRestoration_knowledge_soundness, Interactive.StateRestoration.stateRestoration_oracle_knowledge_soundness, Interactive.StateRestoration.stateRestoration_knowledge_soundness_privateCoins, Interactive.StateRestoration.stateRestoration_oracle_knowledge_soundness_privateCoins
statement: formalized
proof: formalized
---

# State-Restoration Knowledge Soundness

Fix a set $Z$ of permitted inputs and an error $\epsilon$. Suppose that, for every $z \in Z$, the interaction-layer round-by-round extractor for $z$ is prover preserving and locally bounded with error $\epsilon$ at every round. Suppose also that its input knowledge state is the input relation $\mathcal{R}_{\mathrm{in}}(z, \cdot)$, and that its terminal knowledge state on every completed path is the output relation $\mathcal{R}_{\mathrm{out}}$ of the verifier's output on that path, after a named equivalence between the adversary's witness type and the terminal witness type.

Then for every state-restoration adversary making at most $Q$ queries, the probability that the selected input $z$ lies in $Z$, the output witness $\mathbb{w}$ is valid for the verifier's actual output, and the input witness extracted backward from $\mathbb{w}$ along the completed path is invalid for $\mathcal{R}_{\mathrm{in}}(z, \cdot)$, is at most

$$
(Q + k) \cdot \epsilon .
$$

The extractor is the named backward map, not an existentially chosen witness. The same bound holds for the closed-oracle variant, where a rejection is never a valid output, and, with private coins of the adversary sampled before the game, for both variants.

## Depends on

- [State-Restoration Experiment](def-sr-experiment.md)
- [Round-by-Round Knowledge Certificate in the Interaction Layer](def-interaction-knowledge-certificate.md)

## Proof

If extraction fails on a valid terminal witness, the completed path contains a challenge at which the knowledge state switches from invalid to valid. Its key was queried by the adversary or by completion. The key's knowledge state depends only on strictly earlier keys, so resampling its answer leaves that state unchanged, and the local bound gives probability at most $\epsilon$ for each of the at most $Q + k$ queries.

## Lean

Formalized as [`Interactive.StateRestoration.stateRestoration_knowledge_soundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.StateRestoration.stateRestoration_knowledge_soundness), [`Interactive.StateRestoration.stateRestoration_oracle_knowledge_soundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.StateRestoration.stateRestoration_oracle_knowledge_soundness), [`Interactive.StateRestoration.stateRestoration_knowledge_soundness_privateCoins`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.StateRestoration.stateRestoration_knowledge_soundness_privateCoins), [`Interactive.StateRestoration.stateRestoration_oracle_knowledge_soundness_privateCoins`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.StateRestoration.stateRestoration_oracle_knowledge_soundness_privateCoins).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1066](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L1066)
