---
declaration: theorem
origin: cited
lean: Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_fullSalt, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge_fullSalt, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_firstMessageBound, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge_firstMessageBound
statement: formalized
proof: formalized
---

# Adaptive zero knowledge with a full-salt or first-message bound

Under the hypotheses of [Adaptive zero knowledge (Chiesa and Orrù 2025, adapted from Theorem 7.1)](thm-dsfs-interaction-zero-knowledge.md), let $Q=t$ and use the honest budget $H$. A second bound on the first hybrid is

$$
\min\left\{1,\frac{Q}{q^{\delta}}+\frac{(Q+H)^2}{q^{c}}\right\}.
$$

The full-salt theorem takes the smaller of this bound and the first-block estimate.

For an empty salt, suppose the protocol starts with a prover message and every value of that first message has probability at most $\mu$ on each related statement and witness. The first-hybrid bound in this case is

$$
\min\left\{1,Q\mu+\frac{(Q+H)^2}{q^{c}}\right\}.
$$

Both theorems use the same simulator and add $z_{\mathrm{IP}}+\sum_i\varepsilon_{\mathrm{cdc},i}$.

## Depends on

- [Adaptive zero knowledge (Chiesa and Orrù 2025, adapted from Theorem 7.1)](thm-dsfs-interaction-zero-knowledge.md)
- [Programmed to simulated (Chiesa and Orrù 2025, adapted from Claims 7.9–7.11)](lem-dsfs-interaction-second-hybrid.md)

## Proof

Except for capacity collisions, the chooser's permutation trace forms a forest. If the first programmed squeeze reuses an input from this trace before a fresh permutation call, that input fixes at most one complete salt. With empty salt it fixes at most one complete encoding of the first prover message. The chooser trace therefore gives at most $Q$ candidates. Capacity collisions cost $Q^2/q^{c}$ in the chooser and $H(2Q+H)/q^{c}$ in the honest phase. The programmed-to-simulated bound is [Programmed to simulated (Chiesa and Orrù 2025, adapted from Claims 7.9–7.11)](lem-dsfs-interaction-second-hybrid.md).

## Lean

Formalized as [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_fullSalt`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_fullSalt), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge_fullSalt`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge_fullSalt), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_firstMessageBound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledgeWith_firstMessageBound), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge_firstMessageBound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_zeroKnowledge_firstMessageBound).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 156](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L156)
