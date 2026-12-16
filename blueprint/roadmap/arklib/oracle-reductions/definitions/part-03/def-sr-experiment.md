---
declaration: definition
origin: cited
lean: Interactive.keyedChallengeSpec, Interactive.SRProver, Interactive.complete, Interactive.srGame, Interactive.SROutcome
statement: formalized
---

# State-Restoration Experiment

A **challenge node** of the protocol tree is the position of a challenge together with the prover messages that precede it. It contains no challenge: the earlier challenges are read from the oracle's answers at the earlier nodes. A **restoration key** is a pair of an input statement and a challenge node. The challenge oracle answers each key with a challenge of that node's type, and is implemented as a lazily sampled random oracle starting from an empty cache.

A **state-restoration adversary** is an oracle computation with access to private coins, the world oracle and the challenge oracle. It queries adaptively, then selects an input statement $z$, a path of prover messages through the tree, and an output. Its query budget $Q$ bounds the queries that a counting predicate selects; the theorems below require the predicate to count every query to the challenge oracle, and it may count other queries too. Under that requirement an adversary with budget $Q$ makes at most $Q$ challenge-oracle queries, and repeated queries count again. The experiment then completes the selected path: at each challenge node of the path, in order, it queries the same oracle at the key of $z$ and that node. The verifier runs on $z$ and the completed view, may query the world oracle, and returns either a rejection or an output statement. The experiment records the adversary's and the verifier's public queries.

The game is an unsalted tree variant of the state-restoration games for IPs and IOPs in ([Chiesa and Yogev 2024](https://snargsbook.org/), Definitions 13.2.1 and 23.2.1) and of ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Definitions 3.12–3.14). Those games key each challenge by a prefix that includes a separate prover-chosen salt field per round. The prover may reuse a salt or choose it from earlier answers, and two moves that differ only in salt can receive different answers there. This game adds no salt: a key holds only the input statement and the challenge node. At a fixed input and fixed preceding prover messages, a salt outside the messages cannot change the key. A protocol can instead encode the salt in a prover message, and the salt then changes every later challenge node. Take the alternating tree of a cited protocol's messages and challenges, with a fixed number of rounds, the same inputs and alphabets, and empty salts. Then the keys of the cited games and of this game correspond one to one, but no theorem proves that this game specializes to the cited ones.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Interactive.keyedChallengeSpec`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.keyedChallengeSpec), [`Interactive.SRProver`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.SRProver), [`Interactive.complete`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.complete), [`Interactive.srGame`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.srGame), [`Interactive.SROutcome`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.SROutcome).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1027](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L1027)
