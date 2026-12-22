---
declaration: theorem
origin: cited
lean: Interactive.DuplexSponge.zeroKnowledgeError, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_of_chooserBound, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge
statement: formalized
proof: formalized
---

# Adaptive zero knowledge (Chiesa and Orrù 2025, adapted from Theorem 7.1)

Under the hypotheses of [Programmed to simulated (Chiesa and Orrù 2025, adapted from Claims 7.9–7.11)](lem-dsfs-interaction-second-hybrid.md), the compiled reduction with a uniform salt of length $\delta$ is adaptively zero knowledge with the simulator of [Zero-knowledge simulator (Chiesa and Orrù 2025, adapted from Construction 7.5)](def-dsfs-interaction-zk-simulator.md) against $t$ public permutation queries. Its error is

$$
\min\left\{1,\frac{t}{q^{\min\{\delta,r\}}}
+\frac{H(2t+H)}{q^{c}}\right\}
+z_{\mathrm{IP}}+\sum_i\varepsilon_{\mathrm{cdc},i},
$$

where $H$ is the honest budget of [Honest permutation budget](def-dsfs-interaction-honest-budget.md).

## Depends on

- [Adaptive zero knowledge of the compiled reduction](def-dsfs-interaction-zk.md)
- [Honest permutation budget](def-dsfs-interaction-honest-budget.md)
- [Nondegenerate rounds](def-dsfs-interaction-nondegenerate.md)
- [Decoder bias along a path](def-dsfs-interaction-decoder-bias.md)

## Proof depends on

- [Real to programmed (Chiesa and Orrù 2025, adapted from Claims 7.6–7.8)](lem-dsfs-interaction-first-hybrid.md)
- [Programmed to simulated (Chiesa and Orrù 2025, adapted from Claims 7.9–7.11)](lem-dsfs-interaction-second-hybrid.md)

## Proof

Apply the two hybrid bounds and the triangle inequality. The first statistical distance is also bounded by one.

## Lean

Formalized as [`Interactive.DuplexSponge.zeroKnowledgeError`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.zeroKnowledgeError), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_of_chooserBound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_of_chooserBound), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 129](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L129)
