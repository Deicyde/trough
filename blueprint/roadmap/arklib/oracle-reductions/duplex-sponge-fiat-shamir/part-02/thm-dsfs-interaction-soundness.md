---
declaration: theorem
origin: cited
lean: Interactive.DuplexSponge.prEvent_soundnessProgram_duplexSpongeFiatShamir_le, Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_soundness
statement: formalized
proof: formalized
---

# DSFS soundness (Chiesa and Orrù 2025, adapted from Theorem 6.1)

If the salted verifier of [Salted verifier](../part-01/def-dsfs-interaction-salted-verifier.md) has state-restoration soundness error $\varepsilon_{\mathrm{IP}}^{\mathrm{sr}}$ against provers making at most $t$ queries counted by $\mathrm{fsKeyedCountsWith}(\mathrm{ambientCounts})$ (keyed verifier-message queries together with selected ambient queries), and the codec is a rate-aligned static codec with positional decoder bias $\varepsilon_{\mathrm{cdc},i}$, then the DSFS verifier is sound in the ideal duplex-sponge world against adversaries making at most $t$ queries counted by $\mathrm{publicQueryCountsWith}(\mathrm{ambientCounts})$, with error

$$
\varepsilon_{\mathrm{NARG}}\le\varepsilon_{\mathrm{IP}}^{\mathrm{sr}}
+\frac{(t+L)^2}{|\Sigma|^{c}}
+t\cdot\max_i\varepsilon_{\mathrm{cdc},i}+\sum_i\varepsilon_{\mathrm{cdc},i}.
$$

## Depends on

- [Soundness budgets](../part-01/def-dsfs-interaction-soundness-budget.md)
- [Salted verifier](../part-01/def-dsfs-interaction-salted-verifier.md)

## Proof depends on

- [Direct verifier](../part-01/lem-dsfs-interaction-direct-verifier.md)
- [Capacity collisions](../part-01/lem-dsfs-interaction-collision.md)
- [Decoder-bias hop](../part-01/lem-dsfs-interaction-bias-hop.md)
- [Translated prover](../part-01/lem-dsfs-interaction-translated-prover.md)

## Proof

The adversary and the verifier make at most $t+L$ sponge queries, which bounds the collision term. Add the decoder-bias hop and apply Fiat–Shamir soundness of the salted verifier to the translated prover.

## Lean

Formalized as [`Interactive.DuplexSponge.prEvent_soundnessProgram_duplexSpongeFiatShamir_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_soundnessProgram_duplexSpongeFiatShamir_le), [`Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_soundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_soundness).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 149](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/soundness.tex#L149)
