---
declaration: theorem
origin: cited
lean: Sumcheck.Summand.sumcheck_completeness_top, Sumcheck.Summand.sumcheck_nonAdaptiveSoundness
statement: formalized
---

# Interaction-layer sum-check security

Let $R$ be a nontrivial commutative semiring with decidable equality. For every summand and every challenge implementation, including one that keeps state, the honest prover takes a true claim to a true final claim and the verifier accepts, with probability $1$. Completeness needs neither a sampler nor finiteness of $R$. Let $R$ moreover be a finite integral domain with a uniform sampler (`SampleableType R`). Then from a false claim with $k$ variables left about a summand of individual degree at most $d$, and with uniform challenges, every prover makes the verifier output a true final claim with probability at most $k \cdot d / |R|$.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Stated as [`Sumcheck.Summand.sumcheck_completeness_top`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Sumcheck.Summand.sumcheck_completeness_top), [`Sumcheck.Summand.sumcheck_nonAdaptiveSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Sumcheck.Summand.sumcheck_nonAdaptiveSoundness); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/sumcheck.tex, line 274](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/sumcheck.tex#L274)
