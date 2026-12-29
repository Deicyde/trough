---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.uniformSalt, Interactive.DuplexSponge.publicPermutationQuery, Interactive.NARG.zkProofProgram, Interactive.NARG.zeroKnowledgeWith
statement: formalized
---

# Adaptive zero knowledge of the compiled reduction

The chooser selects a statement and a witness in the input relation. The real experiment runs the compiled prover and its terminal computation, then gives the proof to the distinguisher. The simulated experiment supplies the simulator's proof and installs its oracle program. A simulated failure gives the experiment result `none`. Zero knowledge with error $\varepsilon$ bounds the statistical distance between the two distributions by $\varepsilon$ for each distinguisher within the query budget. The chooser and, for each proof, the combined two stages make at most $t$ forward or inverse permutation queries. Hash queries, ambient queries and private coins are outside this budget.

## Depends on

- [Zero-knowledge simulator (Chiesa and Orrù 2025, adapted from Construction 7.5)](def-dsfs-interaction-zk-simulator.md)
- [Adaptive NARG zero knowledge (Chiesa and Orrù 2025, Definition 7.4) (Chiesa and Yogev 2024, Definition 7.1.8)](../../definitions/part-03/def-adaptive-zk.md)

## Lean

Formalized as [`Interactive.DuplexSponge.uniformSalt`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.uniformSalt), [`Interactive.DuplexSponge.publicPermutationQuery`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.publicPermutationQuery), [`Interactive.NARG.zkProofProgram`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.NARG.zkProofProgram), [`Interactive.NARG.zeroKnowledgeWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.NARG.zeroKnowledgeWith).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 49](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L49)
