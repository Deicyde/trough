---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.KeyLemma.hyb0_hyb4_tv_le, Interactive.DuplexSponge.KeyLemma.dsfs_canonicalFS_tv_le
statement: formalized
proof: formalized
---

# Logged DSFS hybrids (Chiesa and Orrù 2025, Section 5, Figure 4)

Each hybrid returns the chosen statement, salted proof, adversary output, verifier verdict and ordered logs of both phases. The ideal game translates its complete sponge log with D2STrace, using empty logs if translation fails. The final game runs the partial D2SAlgo prover against the salted Fiat–Shamir oracle and uses the ordinary salted verifier. In the wrapper games, a prover abort returns no observation, and a verifier abort rejects with the logs observed up to that point.

Suppose the static codec is rate-aligned and has positive verifier-message lengths. Write $N=t+L$, where $L$ is the verifier's sponge-query bound. The four transitions give a statistical-distance bound of

$$
\frac{2N^2}{|\Sigma|^{c}}+N\max_i\varepsilon_{\mathrm{cdc},i}.
$$

Comparing the same endpoints by switching to direct verification before changing the sampler also gives

$$
\frac{2N^2}{|\Sigma|^{c}}
+t\max_i\varepsilon_{\mathrm{cdc},i}+\sum_i\varepsilon_{\mathrm{cdc},i}.
$$

## Depends on

- [Soundness budgets](../part-01/def-dsfs-interaction-soundness-budget.md)
- [Capacity collisions](../part-01/lem-dsfs-interaction-collision.md)
- [Decoder-bias hop](../part-01/lem-dsfs-interaction-bias-hop.md)

## Proof

On collision-free paths the first hybrid recovers the same ordered log as the ideal experiment, using a shared cache of uniform words. The second hybrid samples uniform verifier messages and uniform decoder preimages. The third reindexes those samples by salted Fiat–Shamir keys and preserves the complete output law. The last removes the verifier-side wrapper. The first and last comparisons each pay $N^2/|\Sigma|^{c}$ for collisions. With the direct verifier, each verifier-message position is charged once and the adaptive prover is charged at most its query bound times the maximum decoder bias.

## Lean

Formalized as [`Interactive.DuplexSponge.KeyLemma.hyb0_hyb4_tv_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.KeyLemma.hyb0_hyb4_tv_le), [`Interactive.DuplexSponge.KeyLemma.dsfs_canonicalFS_tv_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.KeyLemma.dsfs_canonicalFS_tv_le).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 110](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/soundness.tex#L110)
