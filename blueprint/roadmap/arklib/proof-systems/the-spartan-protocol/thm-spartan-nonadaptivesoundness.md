---
declaration: theorem
origin: cited
lean: Spartan.totalError, Spartan.error_ledger, Spartan.sum_spartanError_le, Spartan.spartan_nonAdaptiveSoundness, Interactive.Choreo.nonAdaptiveSoundness_of_rbrSoundnessUsing_le
statement: formalized
---

# Soundness

Along every path of the protocol the per-challenge errors sum to at most

$$
\frac{\ell_m}{q} + \ell_m \cdot \frac{3}{q} + \frac{1}{q} + \ell_n \cdot \frac{2}{q}
= \frac{4\ell_m + 2\ell_n + 1}{q}.
$$

Under the assumptions of Theorem [Round-by-round soundness and knowledge soundness](thm-spartan-rbr.md), the Spartan verifier is sound with error $(4\ell_m + 2\ell_n + 1)/q$ for the instances that have no satisfying witness. The soundness game draws a fresh uniform challenge at every challenge node (`.ofStateless`). The proof applies the interaction-layer theorem `Interactive.Choreo.nonAdaptiveSoundness_of_rbrSoundnessUsing_le`: if a verifier is round-by-round sound and the errors along every path sum to at most $E$, it is sound with error $E$.

## Depends on

- [Round-by-round soundness and knowledge soundness](thm-spartan-rbr.md)

## Lean

Stated as [`Spartan.totalError`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.totalError), [`Spartan.error_ledger`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.error_ledger), [`Spartan.sum_spartanError_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.sum_spartanError_le), [`Spartan.spartan_nonAdaptiveSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Spartan.spartan_nonAdaptiveSoundness), [`Interactive.Choreo.nonAdaptiveSoundness_of_rbrSoundnessUsing_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.Choreo.nonAdaptiveSoundness_of_rbrSoundnessUsing_le); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/spartan.tex, line 125](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/spartan.tex#L125)
