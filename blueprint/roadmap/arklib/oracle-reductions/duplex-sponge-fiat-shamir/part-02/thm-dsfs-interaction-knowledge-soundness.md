---
declaration: theorem
origin: cited
lean: Interactive.DuplexSponge.prEvent_extractionProgram_duplexSpongeFiatShamir_le, Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_knowledgeSoundnessWith, Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_knowledgeSoundnessWith_of_sr
statement: formalized
proof: formalized
---

# DSFS knowledge soundness (Chiesa and Orrù 2025, adapted from Theorem 6.2)

If the Fiat–Shamir verifier of the salted verifier of [Salted verifier](../part-01/def-dsfs-interaction-salted-verifier.md) is knowledge sound with extractor $E$, the salted output decoders and error $\kappa_{\mathrm{FS}}$ against provers making at most $t$ queries counted by $\mathrm{fsKeyedCountsWith}(\mathrm{ambientCounts})$ (keyed verifier-message queries together with selected ambient queries), and the codec is a rate-aligned static codec whose verifier messages have positive encoded length, then the DSFS verifier is knowledge sound in the ideal duplex-sponge world with the extractor of [DSFS extractor](def-dsfs-interaction-extractor.md) against adversaries making at most $t$ queries counted by $\mathrm{publicQueryCountsWith}(\mathrm{ambientCounts})$, with error

$$
\kappa_{\mathrm{NARG}}\le\kappa_{\mathrm{FS}}
+\frac{(t+L)^2}{|\Sigma|^{c}}
+t\cdot\max_i\varepsilon_{\mathrm{cdc},i}+\sum_i\varepsilon_{\mathrm{cdc},i}.
$$

The input and output relations are sets of statement-witness pairs. The same holds with $\kappa_{\mathrm{FS}}$ replaced by the state-restoration knowledge soundness error $\kappa_{\mathrm{IP}}^{\mathrm{sr}}$ of the salted verifier, for the extractor built from a state-restoration extractor.

## Depends on

- [DSFS extractor](def-dsfs-interaction-extractor.md)
- [Soundness budgets](../part-01/def-dsfs-interaction-soundness-budget.md)
- [Salted verifier](../part-01/def-dsfs-interaction-salted-verifier.md)

## Proof depends on

- [Extraction hybrids](lem-dsfs-interaction-direct-extraction.md)
- [Decoder-bias hop and translated prover for extraction](lem-dsfs-interaction-extraction-fiat-shamir.md)

## Proof

After the extraction hybrids, replace decoded uniform words by uniform verifier messages at the cost of the decoder bias. The last game is the salted Fiat–Shamir extraction game against the translated prover that also returns the adversary's output, with $E$ run on the rebuilt logs.

## Lean

Formalized as [`Interactive.DuplexSponge.prEvent_extractionProgram_duplexSpongeFiatShamir_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_extractionProgram_duplexSpongeFiatShamir_le), [`Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_knowledgeSoundnessWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_knowledgeSoundnessWith), [`Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_knowledgeSoundnessWith_of_sr`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir_knowledgeSoundnessWith_of_sr).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 276](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L276)
