---
declaration: theorem
origin: cited
lean: Interactive.KnowledgeStateFunction.srExtractor, Interactive.Verifier.srKnowledgeSoundnessWith_of_rbrKnowledgeSoundness, Interactive.Verifier.srKnowledgeSoundnessWith_of_rbrKnowledgeSoundness_of_factors, Interactive.Verifier.srKnowledgeSoundness_of_rbrKnowledgeSoundness, Interactive.Verifier.srKnowledgeSoundness_of_rbrKnowledgeSoundness_uniform, Interactive.Choreo.srKnowledgeSoundness_of_rbrKnowledgeSoundness
statement: formalized
proof: formalized
---

# State-Restoration Knowledge Soundness

Suppose the verifier is round-by-round knowledge sound with error $\epsilon_c$ at each challenge node $c$, under uniform challenges: there is a knowledge certificate, locally bounded with these node errors, whose terminal witnesses are valid when the verifier can accept with an output related to them by the terminal relation. Its states need not coincide with the relations at the endpoints. Two one-way implications connect them: a true root state yields, through the root extraction map, a witness in the input relation; and a valid terminal witness yields, through the leaf map, a true state at the leaf.

Suppose also that a **terminal decoder** maps the converted witness of [State-Restoration Soundness and Knowledge Soundness](def-interaction-sr-notions.md) to an optional terminal witness, and that it is compatible with the output relation: for every input statement $z$, every transcript $\tau$, every output $t$ that the verifier, from some world state, can accept on $z$ and $\tau$, and every external witness $w$ with $(t, w)$ in the output relation, decoding $\texttt{readWitness}(w)$ succeeds and gives a terminal witness related to $t$ by the terminal relation. The condition covers every such $w$, not only the witnesses that the payload reader returns. The theorem needs it. Take a verifier with no challenges that accepts, an empty input relation, an empty terminal relation and a knowledge state that is false everywhere. The other conditions hold and the bound is zero, yet extraction fails with probability one against an adversary whose output lies in a nonempty output relation. Consider adversaries that make at most $Q$ challenge-oracle queries, counted as in [State-Restoration Experiment](def-sr-experiment.md). Then the completed-view extractor, which decodes the converted witness and runs the named backward maps along the completed transcript, gives state-restoration knowledge soundness at every budget $Q$ with error

$$
Q \cdot \sup_c \epsilon_c + \sup_{\text{paths } p} \sum_{c \text{ on } p} \epsilon_c .
$$

With node errors at most $e$ and at most $k$ challenge nodes per path, the error is at most $(Q + k) \cdot e$. The extractor uses no oracle and neither query log. When backward extraction, on every successful decode with valid acceptance, equals a given function of the input and the prover messages, the deterministic extractor that applies this function has the same error. It has the prover-message form of ([Chiesa and Yogev 2024](https://snargsbook.org/), Construction 31.3.2).

## Depends on

- [State-Restoration Soundness and Knowledge Soundness](def-interaction-sr-notions.md)
- [Round-by-Round Knowledge Certificate in the Interaction Layer](def-interaction-knowledge-certificate.md)

## Proof

Suppose the verifier accepts with an output related to the decoded output witness, and extraction fails. By the compatibility condition, the terminal decoder gives a valid terminal witness, whose state at the leaf is true. The state at the root is false, because a true root state would give a witness in the input relation. Prover messages carry a true state backward to a true state. The completed path therefore contains a challenge at which the knowledge state switches from false to true. The rest of the argument follows [Round-by-Round Soundness Implies State-Restoration Soundness](thm-sr-soundness.md), with one difference. Backward extraction gives the witness at which the knowledge state switches, and that witness can depend on the answer at the switching challenge and on the whole later transcript. Resampling the key's answer fixes the history of the prefix and the witness predicate at the prefix, which depend only on strictly earlier keys. The local bound then controls the event that some later witness makes the step bad: the state before the challenge is false at the witness given by the extraction step, and the state after it is true. This event contains the actual switch. Because it covers every later witness, the proof holds for a completion that the adversary chooses adaptively after seeing the answer. Charging each query its node error gives the bound.

## Lean

Formalized as [`Interactive.KnowledgeStateFunction.srExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.KnowledgeStateFunction.srExtractor), [`Interactive.Verifier.srKnowledgeSoundnessWith_of_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srKnowledgeSoundnessWith_of_rbrKnowledgeSoundness), [`Interactive.Verifier.srKnowledgeSoundnessWith_of_rbrKnowledgeSoundness_of_factors`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srKnowledgeSoundnessWith_of_rbrKnowledgeSoundness_of_factors), [`Interactive.Verifier.srKnowledgeSoundness_of_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srKnowledgeSoundness_of_rbrKnowledgeSoundness), [`Interactive.Verifier.srKnowledgeSoundness_of_rbrKnowledgeSoundness_uniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Verifier.srKnowledgeSoundness_of_rbrKnowledgeSoundness_uniform), [`Interactive.Choreo.srKnowledgeSoundness_of_rbrKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Choreo.srKnowledgeSoundness_of_rbrKnowledgeSoundness).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1158](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L1158)
