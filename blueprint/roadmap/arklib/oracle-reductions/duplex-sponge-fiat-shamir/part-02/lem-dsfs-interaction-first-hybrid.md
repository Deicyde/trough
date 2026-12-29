---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.FirstHybrid.programmedHonestGame, Interactive.DuplexSponge.FirstHybridBound.zkRealExp_tv_programmedHonestGame_le_bound
statement: formalized
proof: formalized
---

# Real to programmed (Chiesa and Orrù 2025, adapted from Claims 7.6–7.8)

In the programmed honest game, new permutation calls during a squeeze receive fresh uniform states. The game installs the resulting edges before the distinguisher's second stage. Suppose the salt is uniform, the chooser makes at most $t$ public permutation queries, and the honest prover makes at most $H$ permutation calls. Then the statistical distance between the real and programmed honest games is at most

$$
\frac{t}{q^{\min\{\delta,r\}}}
+\frac{H(2t+H)}{q^{c}}.
$$

## Depends on

- [Adaptive zero knowledge of the compiled reduction](def-dsfs-interaction-zk.md)
- [Honest permutation budget](def-dsfs-interaction-honest-budget.md)
- [Counted prover queries](../../definitions/part-03/def-counted-queries.md)

## Proof

The two games agree except on a salt-prefix hit or a capacity collision. A chooser edge matching the first honest permutation input fixes the first $\min\{\delta,r\}$ salt symbols. The chooser has at most $t$ such candidates. For a fresh answer after $j$ honest calls, there are at most $2(t+j)+1$ forbidden capacities. Summing over the honest calls gives $H(2t+H)/q^{c}$.

## Lean

Formalized as [`Interactive.DuplexSponge.FirstHybrid.programmedHonestGame`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.FirstHybrid.programmedHonestGame), [`Interactive.DuplexSponge.FirstHybridBound.zkRealExp_tv_programmedHonestGame_le_bound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.FirstHybridBound.zkRealExp_tv_programmedHonestGame_le_bound).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 79](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L79)
